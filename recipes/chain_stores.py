"""US chain store locations: how many each fast food brand runs, and the newest rows."""
import sys
sys.path.insert(0, __file__.rsplit("/recipes/", 1)[0])
from specstream_data import describe, sample

for page in ("/data/store-locations/category/fast-food", "/data/store-locations/brand/subway"):
    info = describe(page)
    print(f"{info['title']}: {info['rows']:,} locations, updated {info['updated']}")
stores = sample("/data/store-locations/category/fast-food")
print(stores[["Brand", "Address", "City", "State", "ZIP", "Phone"]].to_string(index=False))
