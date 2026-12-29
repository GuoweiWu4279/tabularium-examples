"""python -m unittest discover tests      (no network: a small API of its own on this machine)"""
import hashlib
import io
import json
import sys
import tempfile
import threading
import unittest
import urllib.parse
import warnings
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import tabularium_markets as tb  # noqa: E402


def parquet(rows):
    b = io.BytesIO()
    pd.DataFrame(rows).to_parquet(b)
    return b.getvalue()


FILES = {"a": parquet({"x": [1, 2]}), "b": parquet({"x": [3]}), "c": parquet({"x": [4, 5, 6]})}
SEEN = []


class Api(BaseHTTPRequestHandler):
    busy = 0

    def log_message(self, *a):
        pass

    def say(self, status, body, **head):
        body = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        for k, v in head.items():
            self.send_header(k.replace("_", "-"), v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def file(self, k, day):
        here = f"http://127.0.0.1:{self.server.server_port}"
        return {"date": day, "files": [{"format": "parquet", "part": 0, "rows": 1, "bytes": len(FILES[k]), "sha256": hashlib.sha256(FILES[k]).hexdigest(), "filename": f"nba.trade.{day}.{k}.parquet", "url": f"{here}/f/{k}"}]}

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        SEEN.append((u.path, q, self.headers.get("Authorization")))
        if u.path == "/v1/datasets":
            if Api.busy:
                Api.busy -= 1
                return self.say(429, {"status": 429, "detail": "slow down"}, Retry_After="0")
            cover = {"first": "2026-12-26", "last": "2026-12-28", "rows": 10, "bytes_parquet": 2_500_000}
            return self.say(200, {"datasets": [{"id": "nba", "tables": [{"id": "trade", "title": "Trades", "about": "One row per trade.", "kind": "daily", "available": True, "coverage": cover}, {"id": "later", "title": None, "kind": "daily", "available": False, "coverage": {}}]}]})
        if u.path == "/v1/datasets/nba/tables/trade":
            return self.say(200, {"columns": [{"name": "x", "type": "int64", "nullable": False, "description": "a number"}]})
        if u.path == "/v1/datasets/nba/tables/trade/files":
            if q.get("cursor") == "two":
                return self.say(200, {"kind": "daily", "partitions": [self.file("c", "2026-12-28")], "next_cursor": None})
            return self.say(200, {"kind": "daily", "partitions": [self.file("a", "2026-12-26"), self.file("b", "2026-12-27")], "next_cursor": "two"})
        if u.path == "/v1/datasets/nba/tables/closing/files":
            return self.say(200, {"kind": "snapshot", "partitions": [self.file("a", None)], "next_cursor": None})
        if u.path.startswith("/f/"):
            assert self.headers.get("Authorization") is None  # the key never goes to the file's address
            return self.say(200, FILES[u.path[3:]])
        self.say(404, {"status": 404, "title": "Not found", "detail": f"No table {u.path}."})

    def do_POST(self):
        q = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        SEEN.append((self.path, q, self.headers.get("Authorization")))
        if "nope" in q["sql"]:
            return self.say(400, {"status": 400, "title": "Bad request", "detail": "No table nope.nope."})
        cols = [{"name": "t", "type": "TIMESTAMP WITH TIME ZONE"}, {"name": "d", "type": "DATE"}, {"name": "n", "type": "HUGEINT"}, {"name": "n", "type": "VARCHAR"}]
        self.say(200, {"columns": cols, "rows": [["2026-12-27T00:00:00.123456Z", "2026-12-27", "12345678901234567890", "a"], ["2026-12-27T00:00:01Z", None, None, None]], "row_count": 2, "truncated": "more" in q["sql"], "read": [{"table": "nba.trade"}], "ms": 3})


class Client(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Api)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.c = tb.Client("tab_test", api=f"http://127.0.0.1:{cls.server.server_port}/")

    def setUp(self):
        SEEN.clear()

    def test_sql(self):
        df = self.c.sql("select 1", "2026-12-27", pd.Timestamp("2026-12-27"))
        self.assertEqual(SEEN[0][1], {"sql": "select 1", "from": "2026-12-27", "to": "2026-12-27", "limit": 10_000})
        self.assertEqual(SEEN[0][2], "Bearer tab_test")
        self.assertEqual(df.iloc[0, 0], pd.Timestamp("2026-12-27T00:00:00.123456Z"))
        self.assertEqual(df.iloc[0, 1], pd.Timestamp("2026-12-27"))
        self.assertEqual(df.iloc[0, 2], 12345678901234567890)
        self.assertEqual(list(df.columns), ["t", "d", "n", "n"])
        self.assertEqual(df.attrs["read"], [{"table": "nba.trade"}])

    def test_sql_says_when_there_was_more(self):
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            self.c.sql("select more")
        self.assertIn("more than these 2 rows", str(w[0].message))

    def test_without_a_key(self):
        c = tb.Client(api=self.c.api)
        c.key = None
        c.sql("select 1")
        self.assertIsNone(SEEN[0][2])
        self.assertEqual(SEEN[0][1]["limit"], 1_000)

    def test_the_api_s_own_words(self):
        with self.assertRaises(tb.TabulariumError) as e:
            self.c.sql("select * from nope.nope")
        self.assertEqual((e.exception.status, e.exception.detail), (400, "No table nope.nope."))

    def test_waits_when_asked_to(self):
        Api.busy = 2
        t = self.c.tables()
        self.assertEqual(len(SEEN), 3)
        self.assertEqual(t.to_dict("records"), [{"table": "nba.trade", "kind": "daily", "first": "2026-12-26", "last": "2026-12-28", "rows": 10, "megabytes": 2.5, "title": "Trades", "about": "One row per trade."}])

    def test_columns(self):
        self.assertEqual(self.c.columns("nba.trade").iloc[0].to_dict(), {"name": "x", "type": "int64", "nullable": False, "description": "a number"})
        with self.assertRaises(ValueError):
            self.c.columns("trade")

    def test_table(self):
        self.assertEqual(self.c.table("nba.trade", "2026-12-26", "2026-12-28").x.tolist(), [1, 2, 3, 4, 5, 6])
        self.assertEqual(self.c.table("nba.closing").x.tolist(), [1, 2])
        with self.assertRaises(ValueError):
            self.c.table("nba.trade")

    def test_download(self):
        with tempfile.TemporaryDirectory() as d:
            got = self.c.download("nba.trade", Path(d) / "new", "2026-12-26", "2026-12-28")
            self.assertEqual([p.name for p in got], ["nba.trade.2026-12-26.a.parquet", "nba.trade.2026-12-27.b.parquet", "nba.trade.2026-12-28.c.parquet"])
            self.assertTrue(all(p.is_file() for p in got))
            got[1].write_bytes(b"broken")
            SEEN.clear()
            self.c.download("nba.trade", Path(d) / "new", "2026-12-26", "2026-12-28")
            self.assertEqual([s[0] for s in SEEN if s[0].startswith("/f/")], ["/f/b"])  # only the broken one again
            self.assertEqual(got[1].read_bytes(), FILES["b"])

    def test_a_file_that_does_not_arrive_whole(self):
        f = {"url": self.c.api + "/f/a", "sha256": "0" * 64, "filename": "x.parquet"}
        with self.assertRaises(tb.TabulariumError):
            self.c._get(f)


if __name__ == "__main__":
    unittest.main()
