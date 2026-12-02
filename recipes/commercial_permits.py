"""US commercial building permits of $250,000 or more: the newest, by value."""
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, sample

info = describe("/data/commercial-permits")
print(f"{info['title']}: {info['rows']:,} permits, {info['period']}")
permits = sample("/data/commercial-permits").sort_values("Value", ascending=False)
print(permits[["Issued", "Value", "City", "Work", "Contractor", "Source"]].to_string(index=False, max_colwidth=40))
