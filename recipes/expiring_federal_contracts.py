"""Federal prime contracts that expire soon under one NAICS code: incumbents, agencies and values."""
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, sample

code = sys.argv[1] if len(sys.argv) > 1 else "541512"
page = f"/data/expiring-contracts/naics/{code}"
info = describe(page)
print(f"{info['title']}: {info['rows']:,} contracts, {info['period']}")
contracts = sample(page).sort_values("Expiration date")
print(contracts[["Expiration date", "Incumbent contractor", "Agency", "Potential value USD", "Set aside", "Source"]].to_string(index=False, max_colwidth=40))
