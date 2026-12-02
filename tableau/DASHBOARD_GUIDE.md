# Tableau Dashboard Guide: "Where the Best Instant Ramen Comes From"

A click-by-click guide for building a one-page interactive dashboard of the ramen analysis and publishing it to
Tableau Public. It assumes you've built the Coffee dashboard once. Things you already know are short; **new skills are
marked 🆕** and explained fully.

**Time:** about 2–3 hours.

**New skills in this one:** a filter that keeps only some rows (🆕 Step 6), a **treemap** (🆕 Step 7), a **constant
reference line** (🆕 Step 5), and **highlight actions** (🆕 Step 8).

---

## Quick screen reminder

| Name | Where |
|---|---|
| **Tabs** | Bottom of the window. The icons to the right of the tabs make a New Worksheet / Dashboard. |
| **Data pane** | Far left. Fields grouped by file; a gray line separates Dimensions (blue, above) from Measures (green, below). |
| **Filters shelf / Marks card** | Middle-left column. Marks card buttons: **Color, Size, Label, Detail, Tooltip**. |
| **Columns / Rows** | Strips across the top of the canvas |
| **Pill** | A field dropped on a shelf. Click its small arrow to change Sum / Average / Count. |

**The two rules from last time still apply:**
1. Set number formats in the **Data pane** → right-click the field → **Default Properties → Number Format**.
2. The two files are linked on `review_id`. **Leave `review_id` as a number in both files.** If you ever change it in
   one file, change it in the other too.

---

## The data

`python tableau/prepare_tableau_data.py` (already run) applies the notebook's cleaning: drops the 3 unrated products,
merges duplicate names (United States → USA, Holland → Netherlands, Sarawak → Malaysia, MAMA → Mama), and keeps only real
Top Ten placements.

| File | Rows | Use it for |
|---|---|---|
| `ramen_tableau.csv` | 2,577 (one per product) | KPI tiles, country ranking, Top Ten, styles |
| `ramen_flavors_long.csv` | 2,837 (one per product × flavor keyword it mentions) | Flavor chart |

Useful fields: `stars` (0–5), `country`, `country_50_plus` (Yes for the 12 countries with 50+ products), `brand`,
`style_group` (Pack, Bowl, Cup, Tray, Other), `top_ten` (Yes/No), `flavor` (long file).

**Why a separate flavor file:** a product like "Spicy Chicken Curry" mentions three flavors, so it needs three rows to
count in each flavor's average. Products with no keyword are labeled "No keyword".

## Colors

| Name | Hex | Use |
|---|---|---|
| Soy | `#3A2A1F` | Main bars, big numbers, titles |
| Chili | `#B23A2E` | Highlights (top results, "above average") |
| Noodle | `#F1D9A6` | Light bars, "below average". Add a **gray border**. |
| Gray | `#9A9A9A` | Reference lines, small text |

These differ in lightness, so they're colorblind-friendly. Don't add a green next to Chili.
**Exact color:** Color → Edit Colors… → double-click an item → type the hex code (no #) in the **Hex** box → OK.

---

## Step 1: Connect the data

1. Open Tableau → **Connect → To a File → Text file** → choose `tableau/ramen_tableau.csv`.
2. From the **Files** list on the left, drag `ramen_flavors_long.csv` onto the canvas next to it.
3. Click the line between the boxes → check it says `review_id` = `review_id`. Both should show a **#** icon.
   Don't change them.
4. Click the `ramen_tableau.csv` box → in the data grid at the bottom, click the **Abc** above `country_map` →
   **Geographic Role → Country/Region** (only needed if you add a map later; it doesn't hurt).
5. Go to Sheet 1 → Data pane → right-click `stars` (in **ramen_tableau.csv**) → **Default Properties → Number Format →
   Number (Custom)** → **2** decimals → OK.

**Heads-up:** `stars`, `country` and `style_group` exist in **both** files. In the Data pane, they're listed under each
file's name. The guide always says which file to use.

---

## Step 2: KPI tiles (4 sheets)

Same method as Coffee: one number per sheet, Marks dropdown → **Text**, **Text → …** to format
(number size 28 bold Soy `3A2A1F`; label size 11 gray), **Hide Title**. Duplicate a finished tile to save time.
All fields come from **ramen_tableau.csv**.

| Sheet name | Drag onto Text | Change pill to | Label | ✅ Shows |
|---|---|---|---|---|
| `KPI Products` | `review_id` | Measure → **Count (Distinct)** | Products rated | **2,577** |
| `KPI Average` | `stars` | Measure → **Average** | Average stars (out of 5) | **3.65** |
| `KPI Countries` | `country` | Measure → **Count (Distinct)** | Countries | **35** |
| `KPI Top Ten` | `review_id` | Measure → **Count (Distinct)**, then drag `top_ten` to **Filters** → check only **Yes** → OK | Top Ten placements | **37** |

---

## Step 3: Country ranking ("Southeast Asia leads")

1. New Worksheet → rename `Countries`.
2. Drag `country` (ramen_tableau.csv) onto **Rows**.
3. Drag `stars` (ramen_tableau.csv) onto **Columns** → pill arrow → **Measure → Average**.
4. **Keep only countries with 50+ products:** drag `country_50_plus` onto **Filters** → check only **Yes** → OK.
   12 bars remain.
5. Sort: hover over the bottom axis → click the **sort icon** until the highest is on top.
6. Color: **Color** → pick Soy (`3A2A1F`).
7. Drag `stars` onto **Label** → **Measure → Average**.
8. Drag `review_id` onto **Tooltip** → **Measure → Count (Distinct)**.
9. Axis: right-click the bottom axis → **Edit Axis… → Fixed** → Start `2.5`, End `4.5`.
10. Title: `Malaysia, Singapore and Indonesia make the highest-rated ramen` → second line:
    `Average stars, countries with 50+ products (axis starts at 2.5)`.

✅ **Check:**

| Country | Avg stars | Products |
|---|---|---|
| Malaysia | 4.16 | 158 |
| Singapore | 4.13 | 109 |
| Indonesia | 4.07 | 126 |
| Japan | 3.98 | 352 |
| Hong Kong | 3.80 | 137 |
| South Korea | 3.79 | 307 |
| Taiwan | 3.67 | 224 |
| USA | 3.46 | 324 |
| China | 3.42 | 169 |
| Thailand | 3.38 | 191 |
| Vietnam | 3.19 | 108 |
| UK | 3.00 | 69 |

---

## Step 4: (optional) Color the top three

1. **Analysis → Create Calculated Field…** → name `Top 3 Country` → formula:
   ```
   IF AVG([stars]) >= 4 THEN "4+ stars" ELSE "Under 4" END
   ```
   (If Tableau asks which `stars`, pick the one from **ramen_tableau.csv**.)
2. Drag it onto **Color** → Edit Colors → "4+ stars" = Chili `B23A2E`, "Under 4" = Soy `3A2A1F`.
   Malaysia, Singapore and Indonesia turn red.

---

## Step 5: Flavor chart ("Curry wins, chicken trails")

1. New Worksheet → rename `Flavors`.
2. From **ramen_flavors_long.csv**, drag `flavor` onto **Rows**.
3. From **ramen_flavors_long.csv**, drag `stars` onto **Columns** → **Measure → Average**.
4. Sort highest on top. Add `stars` (long file) to **Label** → Average.
5. Color by above/below average: **Analysis → Create Calculated Field…** → name `Flavor vs Average` →
   ```
   IF AVG([stars]) > 3.65 THEN "Above average" ELSE "At or below average" END
   ```
   (pick the long file's `stars` if asked) → OK → drag onto **Color** → "Above average" = Chili `B23A2E`,
   "At or below average" = Noodle `F1D9A6` → OK → **Color → Border** → gray.
6. Drag `review_id` (long file) onto **Tooltip** → **Measure → Count (Distinct)**.

### 🆕 Constant reference line
A reference line usually uses the chart's own average. Here the chart's average would count multi-flavor products more
than once, so you'll type the true overall average yourself.

7. Click the **Analytics** tab (top of the left column, next to **Data**).
8. Drag **Reference Line** onto the chart → drop it on **Table**.
9. In the box: **Value** dropdown → choose **Constant** → type `3.65`.
   **Label** → **Custom** → type `All ramen: 3.65` → **Line** → dashed, gray → **OK**.
10. Click the **Data** tab to go back to your fields.
11. Axis: right-click → **Edit Axis… → Fixed** → Start `3`, End `4.2`.
12. Title: `Curry and tom yum flavors rate highest; chicken rates lowest` → second line:
    `Average stars by flavor keyword in the product name (axis starts at 3)`.

✅ **Check:**

| Flavor | Avg stars | Products | Color |
|---|---|---|---|
| Curry / Tom yum | 4.00 | 213 | Chili |
| Pork | 3.71 | 150 | Chili |
| No keyword | 3.71 | 1,230 | Chili |
| Spicy | 3.64 | 397 | Noodle |
| Miso | 3.64 | 41 | Noodle |
| Seafood | 3.63 | 246 | Noodle |
| Beef | 3.51 | 232 | Noodle |
| Chicken | 3.39 | 328 | Noodle |

---

## Step 6: 🆕 Top Ten brands ("Who wins the Top Ten")

This chart uses only the 37 products that made a Top Ten list. You'll filter the sheet to just those rows.

1. New Worksheet → rename `Top Ten Brands`.
2. Drag `top_ten` (ramen_tableau.csv) onto **Filters** → a box opens listing **No** and **Yes** → check only **Yes** → OK.
   Now this sheet only "sees" the 37 Top Ten products.
3. Drag `brand` onto **Rows**.
4. Drag `review_id` onto **Columns** → pill arrow → **Measure → Count (Distinct)**. Bars appear: placements per brand.
5. Sort highest on top. Drag `review_id` onto **Label** → **Count (Distinct)**.
6. **Show only brands with 2 or more placements** (20 brands is too many for a dashboard):
   - Right-click the `Top Ten: Yes` pill on Filters → **Add to Context** (it turns gray). This makes it run first;
     without it, the next filter counts every product a brand makes and all 20 brands pass.
   - Drag `brand` onto **Filters** → **Use all** → **Condition** tab → **By field:** `Review Id`,
     **Count (Distinct)**, `>=`, `2` → OK. Nine brands remain.
7. Color: click **Color** → pick Soy (`3A2A1F`). One color is fine here.
8. Drag `country` onto **Tooltip** so hovering shows where each brand is from.
9. Title: `Prima Taste and Mama lead the Top Ten lists` → second line:
   `Top Ten placements by brand (brands with 2+ placements)`.

✅ **Check:** Prima Taste 5, Mama 4, MyKuali 3, Nongshim 3, Indomie 3, Mamee 2, Sapporo Ichiban 2, Paldo 2, Myojo 2.
(All 37 Top Ten products are rated 4–5 stars.)

---

## Step 7: 🆕 Packaging styles as a treemap

A **treemap** shows each category as a rectangle: bigger rectangle = more products, darker color = higher rating.

1. New Worksheet → rename `Styles`.
2. Drag `style_group` (ramen_tableau.csv) onto **Filters** → uncheck **Other** (only 10 products) → OK.
3. Marks dropdown → **Square**.
4. Drag `review_id` onto **Size** → pill arrow → **Measure → Count (Distinct)**.
   Rectangles appear, sized by product count.
5. Drag `stars` onto **Color** → **Measure → Average** → **Color → Edit Colors…** → **Palette:** *Custom Sequential*
   → click the right-end square → pick a brown → leave **Stepped Color** unchecked. (A sequential palette only lets
   you set the dark end; Tableau fades the light end automatically.) **Color → Border** → white.
   Also drag `style_group` onto **Label** (step 6) before judging the colors: without it there is only one rectangle.
6. Drag `style_group` onto **Label**. Then drag `review_id` onto **Label** (Count Distinct) and `stars` onto **Label**
   (Average). Each rectangle now shows its name, count and rating.
7. Optional tidy label: **Label → …** → arrange as:
   ```
   <style_group>
   <CNTD(review_id)> products
   <AVG(stars)> stars
   ```
8. Title: `Packs dominate, and cups rate lowest` → second line:
   `Size = number of products, color = average stars`.

✅ **Check:**

| Style | Products | Avg stars |
|---|---|---|
| Pack | 1,528 (biggest) | 3.70 |
| Bowl | 481 | 3.67 |
| Cup | 450 | 3.50 (lightest) |
| Tray | 108 (smallest) | 3.55 |

---

## Step 8: Build the dashboard

1. **New Dashboard** icon → rename `Ramen Dashboard`.
2. **Size → Fixed size → Custom** → Width `1200`, Height `950`.
3. Check **Show dashboard title** → double-click it → `Where the Best Instant Ramen Comes From` → Enter → smaller line:
   `2,577 instant ramen reviews from 35 countries (The Ramen Rater)` → OK.
4. **KPI row:** drag a **Horizontal** container (Objects, bottom left) to the top → drag in the four KPI sheets side by side.
5. **Middle row:** Horizontal container → `Countries` (left), `Flavors` (right).
6. **Bottom row:** Horizontal container → `Top Ten Brands` (left), `Styles` (right).
7. Container edge → arrow menu → **Distribute Contents Evenly**. Remove extra legends (click legend → **X**).
8. **Footer:** drag a **Text** object to the bottom →
   `Data: The Ramen Rater via Kaggle (residentmario). Analysis and dashboard: Bryan Larison.`

### 🆕 Highlight action (instead of a filter)
Last time, clicking the map **filtered** the other charts. This time, use **highlight**: other charts stay complete,
and matching marks light up.

1. **Dashboard → Actions… → Add Action → Highlight…**
2. Source Sheets: check `Countries`. Run action on: **Select**.
3. Target Sheets: check `Top Ten Brands`.
4. Target Highlighting: **Selected Fields** → check `country` → OK → OK.
5. Test: click **Malaysia**. Malaysian brands (Mamee, MyKuali, Prima Taste…) stay bright and the rest fade.
   Click empty space to reset.

### Filter action (same as Coffee)
1. **Dashboard → Actions… → Add Action → Filter…**
2. Source: `Countries`. Run on: **Select**. Targets: `Flavors`, `Styles`.
   Clearing the selection: **Show all values** → OK.
3. Test: click **Japan**. The flavor and style charts change to Japanese products only.

---

## Step 9: Publish, screenshot, README

1. **Server → Tableau Public → Save to Tableau Public As…** → name `Where the Best Instant Ramen Comes From`.
   (Or open the workbook in the free Tableau Public app and save from there.)
2. On the web page: **Edit Details** → add a one-sentence description → Save → copy the link.
3. Screenshot (**Win + Shift + S**) → save as `figures/tableau_dashboard.png` in this repo (make the `figures` folder
   if it doesn't exist).
4. Save the workbook as `tableau/Ramen dashboard.twb` and tell Claude it's ready to commit.

**Resume bullet** (Projects → Ramen Ratings Consumer Analysis):
> Built an interactive Tableau dashboard of 2,577 instant ramen reviews from 35 countries, showing which markets,
> brands, flavors and packaging styles earn the highest ratings

**LinkedIn post** (draft, put it in your own words):
> Which countries make the best instant ramen? I analyzed 2,577 product reviews and built an interactive Tableau
> dashboard to find out.
> - Malaysia, Singapore and Indonesia have the highest average ratings.
> - Curry and tom yum flavors average 4.0 stars; chicken flavors trail at 3.4.
> - Prima Taste and Mama have the most Top Ten placements.
> Explore it here: [link]  #DataAnalytics #Tableau #ConsumerInsights
