"""Python client for Tabularium (https://tabularium.markets): sports and prediction market data, recorded as it happened.

    import tabularium_markets as tb

    tb.sql("select method, count(*) as bouts from core.bouts group by method order by bouts desc")   # UFC history: no key needed

    c = tb.Client("tab_...")                                               # or set TABULARIUM_API_KEY
    c.tables()                                                             # every table: since when, how many rows
    c.columns("nba.injury")                                                # what each column means
    c.table("nfl.closing")                                                 # a whole table as a DataFrame
    c.table("nba.injury", "2026-12-26", "2026-12-28")                      # a table kept by day: from which UTC day to which
    c.sql("select * from nba.trade limit 5", "2026-12-27", "2026-12-27")   # any SELECT, in DuckDB's SQL
    c.download("nhl.trade", "data", "2026-12-27", "2026-12-27")            # the Parquet files, each checked against its sha256
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

__version__ = "0.1.0"
__all__ = ["Client", "TabulariumError", "sql", "tables", "columns", "table", "files", "download"]
API = "https://api.tabularium.markets"
AGENT = f"tabularium-markets-python/{__version__}"
WAIT = 65  # the longest pause the API may ask for before we give up: its limits are per minute


class TabulariumError(Exception):
    """The API's own words when it gave no data. `status` is the HTTP status."""

    def __init__(self, status: int, detail: str):
        super().__init__(f"{detail} (HTTP {status})")
        self.status, self.detail = status, detail


def _names(table: str) -> tuple[str, str]:
    dataset, dot, name = table.partition(".")
    if not (dataset and dot and name):
        raise ValueError(f"write a table as dataset.table, for example nfl.closing (got {table!r})")
    return dataset, name


def _day(d) -> str | None:
    return None if d is None else pd.Timestamp(d).strftime("%Y-%m-%d")


class Client:
    """One key, one address. Without a key you can list every table and query the UFC history (`core`) and `coverage` datasets."""

    def __init__(self, key: str | None = None, api: str | None = None, timeout: float = 120):
        self.key = key or os.environ.get("TABULARIUM_API_KEY") or None
        self.api = (api or os.environ.get("TABULARIUM_API") or API).rstrip("/")
        self.timeout = timeout

    # ---------------------------------------------------------------- asking
    def _open(self, request, tries: int = 5):
        for n in range(tries):
            try:
                return urllib.request.urlopen(request, timeout=self.timeout)
            except urllib.error.HTTPError as e:
                asked = e.headers.get("Retry-After") or ""
                pause = int(asked) if asked.isdigit() else 2**n
                if e.code in (429, 502, 503, 504) and n + 1 < tries and pause <= WAIT:
                    time.sleep(pause)
                    continue
                try:
                    said = json.load(e)
                    detail = said.get("detail") or said.get("title") or e.reason
                except (ValueError, AttributeError):
                    detail = str(e.reason)
                raise TabulariumError(e.code, detail) from None
            except (urllib.error.URLError, ConnectionError, TimeoutError):
                if n >= 2:
                    raise
                time.sleep(2**n)

    def _ask(self, path: str, body: dict | None = None, **params) -> dict:
        params = {k: v for k, v in params.items() if v is not None}
        url = self.api + path + ("?" + urllib.parse.urlencode(params) if params else "")
        head = {"User-Agent": AGENT, "Accept": "application/json"}
        if self.key:
            head["Authorization"] = f"Bearer {self.key}"
        if body is not None:
            head["Content-Type"] = "application/json"
        with self._open(urllib.request.Request(url, headers=head, data=json.dumps(body).encode() if body is not None else None)) as r:
            return json.load(r)

    def sql(self, query: str, start=None, end=None, limit: int | None = None) -> pd.DataFrame:
        """The answer to one SELECT (DuckDB's SQL; tables are written dataset.table). `start`, `end`: the UTC days to read of
        tables kept by day; the big ones need them. An answer holds up to 10,000 rows (1,000 without a key) and warns when there
        were more. What it was worked out from is in `.attrs["read"]`."""
        body = {"sql": query, "from": _day(start), "to": _day(end), "limit": limit or (10_000 if self.key else 1_000)}
        a = self._ask("/v1/query", {k: v for k, v in body.items() if v is not None})
        df = pd.DataFrame(a["rows"], columns=[c["name"] for c in a["columns"]])
        for i, c in enumerate(a["columns"]):
            kind = c["type"].upper()
            if kind.startswith("TIMESTAMP"):
                df.isetitem(i, pd.to_datetime(df.iloc[:, i], utc=True, format="ISO8601"))
            elif kind == "DATE":
                df.isetitem(i, pd.to_datetime(df.iloc[:, i]))
            elif kind in ("BIGINT", "UBIGINT", "HUGEINT") and df.iloc[:, i].map(type).eq(str).any():  # too long for JSON: came as text
                df.isetitem(i, df.iloc[:, i].map(int, na_action="ignore"))
        df.attrs.update(read=a["read"], truncated=a["truncated"])
        if a["truncated"]:
            warnings.warn(f"there were more than these {len(df):,} rows: group, filter or raise limit (up to 10,000)", stacklevel=2)
        return df

    # ---------------------------------------------------------------- what there is
    def tables(self) -> pd.DataFrame:
        """Every table: its name, how it is kept (by day, or whole), the first and last day, how many rows, and what one row is."""
        out = []
        for d in self._ask("/v1/datasets")["datasets"]:
            for t in d["tables"]:
                if t["available"]:
                    c = t["coverage"]
                    out.append({"table": f"{d['id']}.{t['id']}", "kind": t["kind"], "first": c["first"], "last": c["last"], "rows": c["rows"],
                                "megabytes": round((c["bytes_parquet"] or 0) / 1e6, 1), "title": t["title"], "about": t.get("about")})
        return pd.DataFrame(out)

    def columns(self, table: str) -> pd.DataFrame:
        """What each column of a table holds: name, type, whether it can be empty, and what it means."""
        d, t = _names(table)
        return pd.DataFrame(self._ask(f"/v1/datasets/{d}/tables/{t}")["columns"])[["name", "type", "nullable", "description"]]

    # ---------------------------------------------------------------- whole files
    def _pages(self, table: str, start=None, end=None):
        """The table's Parquet files, page by page: links last 15 minutes, so each page is asked for when it is needed."""
        d, t = _names(table)
        path = f"/v1/datasets/{d}/tables/{t}/files"
        ask = {"format": "parquet", "from": _day(start), "to": _day(end), "limit": 31}
        while True:
            page = self._ask(path, **ask)
            if page["kind"] == "daily" and (start is None or end is None):
                raise ValueError(f"{table} is kept by day: say from which UTC day to which, for example start='2026-12-27', end='2026-12-27'")
            yield [{"date": p["date"], **f} for p in page["partitions"] for f in p["files"]]
            if not page["next_cursor"]:
                return
            ask = {"format": "parquet", "cursor": page["next_cursor"]}

    def files(self, table: str, start=None, end=None) -> list[dict]:
        """The table's Parquet files: filename, day, rows, bytes, sha256 and a download link that lasts 15 minutes."""
        return [f for page in self._pages(table, start, end) for f in page]

    def _get(self, f: dict) -> bytes:
        for _ in range(3):
            with self._open(urllib.request.Request(f["url"], headers={"User-Agent": AGENT})) as r:
                data = r.read()
            if hashlib.sha256(data).hexdigest() == f["sha256"]:
                return data
        raise TabulariumError(200, f"{f['filename']} did not arrive whole three times in a row")

    def table(self, table: str, start=None, end=None, columns: list[str] | None = None) -> pd.DataFrame:
        """A table as one DataFrame. Tables kept by day need `start` and `end` (UTC days, both included)."""
        got = []
        with ThreadPoolExecutor(4) as pool:
            for page in self._pages(table, start, end):
                got += pool.map(lambda f: pd.read_parquet(io.BytesIO(self._get(f)), columns=columns), page)
        full = [g for g in got if len(g)] or got[:1]
        return pd.concat(full, ignore_index=True) if full else pd.DataFrame(columns=columns)

    def download(self, table: str, folder: str | os.PathLike = ".", start=None, end=None) -> list[Path]:
        """Saves the table's Parquet files in `folder` and returns their paths. A file that is there already is not fetched again."""
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)

        def save(f):
            path = folder / f["filename"]
            if not (path.is_file() and path.stat().st_size == f["bytes"] and hashlib.sha256(path.read_bytes()).hexdigest() == f["sha256"]):
                part = path.with_name(path.name + ".part")
                part.write_bytes(self._get(f))
                os.replace(part, path)
            return path

        with ThreadPoolExecutor(4) as pool:
            return [p for page in self._pages(table, start, end) for p in pool.map(save, page)]


def sql(query: str, start=None, end=None, limit: int | None = None) -> pd.DataFrame:
    """`Client().sql(...)`: with the key in TABULARIUM_API_KEY, or without one for the UFC history."""
    return Client().sql(query, start, end, limit)


def tables() -> pd.DataFrame:
    """`Client().tables()`."""
    return Client().tables()


def columns(table: str) -> pd.DataFrame:
    """`Client().columns(...)`."""
    return Client().columns(table)


def table(name: str, start=None, end=None, columns: list[str] | None = None) -> pd.DataFrame:
    """`Client().table(...)`."""
    return Client().table(name, start, end, columns)


def files(table: str, start=None, end=None) -> list[dict]:
    """`Client().files(...)`."""
    return Client().files(table, start, end)


def download(table: str, folder: str | os.PathLike = ".", start=None, end=None) -> list[Path]:
    """`Client().download(...)`."""
    return Client().download(table, folder, start, end)
