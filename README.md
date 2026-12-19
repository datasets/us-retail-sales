Online and mail-order shops took 17.5% of US retail sales in 2025, up from 2% in 1992. In all, Americans spent $8.35 trillion in 2025 in shops, restaurants and bars. This dataset gives the Census Bureau's monthly estimates of retail and food services sales by kind of business since January 1992, both seasonally adjusted and not.

## What stands out

- **Food and drink stores (grocers, specialist food shops and liquor stores) have lost ground**: from 21% of retail sales in 1992 to 14% in 2025. Clothing, shoe and jewellery stores fell from 7% to 4%.
- **Eating out has gained**: restaurants and bars took 12% of all retail and food services spending in 2025, against 10% in 1992.
- **Motor vehicle dealers and parts stores still take more than a fifth of retail sales** (22% in 2025), as they did in 1992.

## Data

- `data/retail-sales.csv`: one row per month, adjustment and kind of business, from January 1992: sales in millions of current dollars, the NAICS code, a series identifier, and whether the figure is preliminary. Kinds of business range from totals ("Retail and food services sales, total", "Retail sales, total") to detailed store types such as grocery stores, gasoline stations, clothing stores, department stores and electronic shopping and mail-order houses.

Figures are not adjusted for price changes. The seasonally adjusted series are also adjusted for holiday and trading-day differences; the unadjusted series are the actual monthly sales, and only those should be added up into years. "Electronic shopping and mail-order houses" are businesses that mainly sell online or by catalogue; it is not the same as the Census Bureau's separate quarterly estimate of e-commerce sales across all retailers. Blanks are figures the Census Bureau suppresses for reliability. The latest month is preliminary and recent months are revised. The Census Bureau periodically re-benchmarks and restates the whole history (since its April 2025 benchmark the series covers only businesses with paid employees), and kind-of-business definitions follow NAICS revisions, so take a single series' history from one download.

## Source and licence

US Census Bureau, [Monthly Retail Trade Survey](https://www.census.gov/retail/index.html): [estimates of monthly retail and food services sales by kind of business, 1992 to present](https://www.census.gov/retail/mrts/www/mrtssales92-present.xlsx). A work of the US federal government, in the public domain in the US, and so is this package. Please credit the US Census Bureau.

## Upkeep

Updated monthly. The Census Bureau updates this table about six weeks after each month ends (after its earlier advance estimate); a GitHub Actions job checks daily, rebuilds the file with `python3 scripts/build.py` (it needs openpyxl), runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2025.
