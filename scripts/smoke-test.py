#!/usr/bin/env python3
"""Installed-plugin smoke test for opensearch-analysis-ansj."""
import json
import os
import time
import urllib.request
import uuid

base = os.environ.get("OS_URL", "http://127.0.0.1:19200").rstrip("/")
version = os.environ.get("OS_VERSION", "2.19.8")


def request(method, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(base + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.load(response)


def await_result(check, seconds=60):
    deadline = time.monotonic() + seconds
    last = None
    while time.monotonic() < deadline:
        try:
            if check():
                return
        except Exception as error:
            last = error
        time.sleep(0.5)
    raise AssertionError(f"Smoke test timed out; last error: {last}")


await_result(lambda: request("GET", "/").get("version", {}).get("number") == version)
plugins = request("GET", "/_nodes/plugins")["nodes"]
assert plugins and all(any(p["name"] == "analysis-ansj" for p in n["plugins"])
                       for n in plugins.values()), "analysis-ansj plugin not loaded on all nodes"

for analyzer in ("index_ansj", "query_ansj"):
    index = "ansj-smoke-" + uuid.uuid4().hex
    request("PUT", "/" + index, {"settings": {"number_of_shards": 1, "number_of_replicas": 0}})
    try:
        def tokens():
            result = request("POST", f"/{index}/_analyze",
                             {"analyzer": analyzer, "text": "中国是一个伟大的国家"})
            return [t["token"] for t in result["tokens"]]
        await_result(lambda: len(tokens()) > 0)
        actual = tokens()
        assert "中国" in actual, f"{analyzer} did not segment 中国: {actual}"
        print(f"PASS {analyzer}: {actual}")
    finally:
        request("DELETE", "/" + index)

cat = request("GET", "/_cat/ansj?h=name&format=json")
assert cat, "CAT ansj endpoint returned no rows"
print(f"PASS _cat/ansj: {len(cat)} rows")
print("SMOKE_ALL_PASS")
