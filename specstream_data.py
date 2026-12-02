"""Read SpecStream's public data lists from Python: describe a list, read its free sample, pull its rows.

Every list has a page on https://specstream.ai/data. Its path is the list's name here.

    describe("/data/tenders")                      no key: row count, columns, price, last update
    sample("/data/tenders")                        no key: the 10 newest rows as a DataFrame
    rows("/data/tenders", max_cents=0)             with a key: prices the rows, charges nothing
    rows("/data/tenders", since="2026-11-01", max_cents=500)   with a key: rows up to that spend

The rows call takes SPECSTREAM_API_KEY from the environment and never spends more than max_cents. A row you
already had from the same list comes again free.
"""

from __future__ import annotations

import io
import json
import os
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

API = "https://api.specstream.ai"


def _get(path: str, params: dict, key: str | None = None) -> bytes:
    url = f"{API}{path}?{urllib.parse.urlencode({k: v for k, v in params.items() if v not in (None, '')})}"
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as answer:
        return answer.read()


def describe(page: str) -> dict:
    """Title, rows, columns, price of the whole list and the day it was updated."""
    return json.loads(_get("/v1/data/lists", {"page": page}))


def sample(page: str) -> pd.DataFrame:
    """The 10 newest rows of the list, free, as a DataFrame."""
    return pd.read_csv(io.BytesIO(_get("/v1/data/lists/sample", {"page": page, "format": "csv"})))


def rows(page: str, max_cents: int, since: str = "", limit: int = 100, new_only: bool = False) -> pd.DataFrame | dict:
    """Rows dated on or after `since`, following the cursor until max_cents is spent or the list ends.
    With max_cents=0 nothing is charged and the price of what waits is returned instead."""
    key = os.environ["SPECSTREAM_API_KEY"]
    params = {"page": page, "since": since, "limit": limit, "max_cents": max_cents, "new_only": "true" if new_only else ""}
    if max_cents == 0:
        return json.loads(_get("/v1/data/lists/rows", params, key))
    frames, spent, cursor = [], 0, ""
    while True:
        try:
            reply = json.loads(_get("/v1/data/lists/rows", {**params, "max_cents": max_cents - spent, "cursor": cursor}, key))
        except urllib.error.HTTPError as error:
            if error.code != 402 or not frames:  # 402: the next page costs more than what is left of max_cents
                raise
            break
        data = reply["rows"]
        if data:
            frames.append(pd.DataFrame(data, columns=None if isinstance(data[0], dict) else reply["columns"]))
        spent += reply.get("price_cents") or 0
        cursor = reply.get("next_cursor")
        if not cursor or spent >= max_cents:
            break
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=describe(page)["columns"])
