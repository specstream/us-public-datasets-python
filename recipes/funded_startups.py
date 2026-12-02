"""Startups that reported money raised on SEC Form D, newest first, and what a month of new rows costs."""
import os
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, rows, sample

info = describe("/data/funded-startups")
print(f"{info['title']}: {info['rows']:,} companies, {info['period']}")
startups = sample("/data/funded-startups")
print(startups[["Filed", "Company", "Industry", "Amount raised", "City", "State", "Source"]].to_string(index=False))
if os.environ.get("SPECSTREAM_API_KEY"):
    quote = rows("/data/funded-startups", max_cents=0, since="2026-11-01")
    print(f"\nRows since Nov 1 waiting: {quote.get('rows_available')}, price {quote['price_cents']} cents (nothing charged)")
