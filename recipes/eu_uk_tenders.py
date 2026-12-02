"""Open public tenders in Europe and the UK: the list, and the tenders closing first."""
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, sample

info = describe("/data/tenders")
print(f"{info['title']}: {info['rows']:,} tenders ({info['period']}), updated {info['updated']}")
tenders = sample("/data/tenders").sort_values("Deadline")
print(tenders[["Deadline", "Country", "Buyer", "Tender", "Estimated value", "Source"]].to_string(index=False, max_colwidth=50))
