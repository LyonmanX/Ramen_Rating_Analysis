"""Build Tableau-ready CSVs from ramen-ratings.csv.

Applies the same cleaning as Ramen_Rating_Analysis.ipynb so the dashboard numbers match the notebook.
Uses only the standard library, so it runs without pandas.

Run from the repo root:  python tableau/prepare_tableau_data.py
Outputs (in tableau/):
  ramen_tableau.csv         one row per rated product, cleaned, with helper fields
  ramen_flavors_long.csv    one row per product x flavor keyword it mentions (for the flavor chart)
"""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

# Same keyword patterns as the notebook
FLAVORS = {
    "Spicy": "spicy|hot|chili|kimchi",
    "Seafood": "shrimp|seafood|fish",
    "Chicken": "chicken",
    "Beef": "beef",
    "Pork": "pork|tonkotsu",
    "Miso": "miso",
    "Curry / Tom yum": "curry|tom yum",
}
COUNTRY_MERGE = {"United States": "USA", "Holland": "Netherlands", "Sarawak": "Malaysia"}
# Names Tableau's built-in map recognises
MAP_NAMES = {"USA": "United States", "UK": "United Kingdom", "Dubai": "United Arab Emirates"}
STYLE_OTHER = {"Box", "Can", "Bar", "Unknown"}

with open(ROOT / "ramen-ratings.csv", encoding="utf-8", newline="") as f:
    raw = list(csv.DictReader(f))

products = []
for r in raw:
    try:
        stars = float(r["Stars"])
    except ValueError:
        continue  # the 3 "Unrated" products
    country = COUNTRY_MERGE.get(r["Country"], r["Country"])
    brand = "Mama" if r["Brand"] == "MAMA" else r["Brand"]
    top = re.match(r"^(\d{4}) #(\d+)", (r["Top Ten"] or "").strip())
    style = (r["Style"] or "").strip().title() or "Unknown"
    variety = (r["Variety"] or "").lower()
    flags = {name: bool(re.search(pat, variety)) for name, pat in FLAVORS.items()}
    products.append({
        "review_id": r["Review #"],
        "brand": brand,
        "variety": (r["Variety"] or "").strip(),
        "country": country,
        "country_map": MAP_NAMES.get(country, country),
        "style": style,
        "style_group": "Other" if style in STYLE_OTHER else style,
        "stars": stars,
        "top_ten": "Yes" if top else "No",
        "top_ten_year": top.group(1) if top else "",
        "top_ten_rank": int(top.group(2)) if top else "",
        **{f"is_{k.split()[0].lower()}": "Yes" if v else "No" for k, v in flags.items()},
        "_flags": flags,
    })

counts = Counter(p["country"] for p in products)
for p in products:
    p["country_50_plus"] = "Yes" if counts[p["country"]] >= 50 else "No"

long_rows = []
for p in products:
    flags = p.pop("_flags")
    matched = [k for k, v in flags.items() if v]
    for name in matched or ["No keyword"]:
        long_rows.append({"review_id": p["review_id"], "flavor": name, "stars": p["stars"],
                          "country": p["country"], "style_group": p["style_group"]})

for name, data in (("ramen_tableau.csv", products), ("ramen_flavors_long.csv", long_rows)):
    with open(OUT / name, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)

print(f"Products: {len(products):,} (removed {len(raw) - len(products)} unrated)")
print(f"Countries: {len(counts)}  |  with 50+ products: {sum(n >= 50 for n in counts.values())}")
print(f"Top Ten placements: {sum(p['top_ten'] == 'Yes' for p in products)}")
print(f"Wrote ramen_tableau.csv and ramen_flavors_long.csv ({len(long_rows):,} rows)")
