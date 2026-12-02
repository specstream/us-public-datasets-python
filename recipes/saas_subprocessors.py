"""Which SaaS company names which vendor as a subprocessor: the newest pairs, and the vendors that recur."""
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, sample

info = describe("/data/subprocessors")
print(f"{info['title']}: {info['rows']:,} pairs, {info['period']}")
pairs = sample("/data/subprocessors")
print(pairs[["Company", "Vendor", "Service", "Processed in", "Status", "Source"]].to_string(index=False, max_colwidth=40))
