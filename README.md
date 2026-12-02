# US public datasets in Python

Clean Python recipes for the live public data lists of [SpecStream](https://specstream.ai/data?src=gh-datasets), the live web data engine. Every list is read from its official source, keeps a source URL on every row, and is updated as the source changes.

| List | Rows on Dec 2, 2026 | Page |
|---|---|---|
| US chain store locations | 1,065,546 locations of 1,451 brands | [/data/store-locations](https://specstream.ai/data/store-locations) |
| Open public tenders, Europe and the UK | 28,513 | [/data/tenders](https://specstream.ai/data/tenders) |
| Startups funded on SEC Form D, 2026 | 6,066 | [/data/funded-startups](https://specstream.ai/data/funded-startups) |
| SaaS subprocessors, company and vendor pairs | 73,153 company and vendor pairs | [/data/subprocessors](https://specstream.ai/data/subprocessors) |
| US commercial building permits, $250K and up | 49,107 | [/data/commercial-permits](https://specstream.ai/data/commercial-permits) |
| Expiring US federal prime contracts, 2026 to 2028 | 306,798 | [/data/expiring-contracts](https://specstream.ai/data/expiring-contracts) |

Each recipe prints the list's live count first, so you always see today's number.

## Run

```bash
pip install -r requirements.txt

python recipes/chain_stores.py
python recipes/eu_uk_tenders.py
python recipes/funded_startups.py
python recipes/saas_subprocessors.py
python recipes/commercial_permits.py
python recipes/expiring_federal_contracts.py 541512   # any 6 digit NAICS code
```

No key is needed to describe a list or read its 10 newest rows.

TypeScript (Node 18+): `npx tsx typescript/specstreamData.ts /data/tenders` does the same with `describe`, `sample` and `rows`.

## The whole list, in code

```python
from specstream_data import describe, sample, rows

describe("/data/tenders")               # rows, columns, price, last update
sample("/data/tenders")                 # the 10 newest rows, free
rows("/data/tenders", max_cents=0)      # prices what waits, charges nothing
rows("/data/tenders", since="2026-11-01", max_cents=500)   # rows up to $5, cursor followed for you
```

`rows` needs `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)). It never spends more than `max_cents`, and a row you already had from the same list comes again free. Every list page also sells the whole file as CSV or Excel.

## Any other list

Describe what you need in plain words and SpecStream builds it from the live web, one row per record with a source URL for each value, and can rerun it on a schedule. New accounts get $2 of free credit, which is 2,000 fast searches, with no card. Fast search is $1 per 1,000 calls at a 938 ms median. The Monthly Pro Pass is $49 a month: 5,000 ready list rows a month across every list and $49 of API credit. [Prices](https://specstream.ai/pricing)

* All lists: [specstream.ai/data](https://specstream.ai/data)
* Moving from Tavily, Exa, Firecrawl or Bing: [specstream.ai/migrate](https://specstream.ai/migrate)

## License

MIT. The data keeps the terms of its official source.
