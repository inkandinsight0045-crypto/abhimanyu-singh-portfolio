# How to check the portfolio

Open a terminal in the unpacked folder. Run `python scripts/check_results.py` with Python 3.10 or later. It uses only the standard library. Leave assertions on. Each calculation keeps full precision until the display step. The printed numbers and the checks use the same CSVs.

## What can be reproduced

Anyone can recalculate the ratios, averages, inequality statistics, sensitivity checks, monthly counts and pilot grid. The field medians, rank sums, test statistic and counts by household are calculated in the private extraction. The public tables retain these summaries. An independent re-extraction requires the original restricted records. The field and fire scripts write back to the data folder. Work on a copy if you have authorised access.

### Featured project · G20 Child Observatory

[Open the interactive dashboard](https://abhimanyusingh.shinyapps.io/g20-child-observatory/). Abhimanyu Singh created the original R Shiny project independently. Choose “Explore the Observatory”. In “Indicator & Trends”, select the under-five mortality rate and spotlight India. In “Child Development Index”, search for India in the country comparison table. The “Data & Methodology” section gives definitions. The Python verification in this kit uses the same four measures in `data/g20_core.csv`. The wider dashboard includes 12 more series for exploration.

1. Count each country and year once. With 19 countries over 2010–2020, the panel has 209 rows. A complete record has both mortality rates, learning-adjusted years of schooling and a child homicide rate. There are 15 such records each in 2010, 2017 and 2018, and 14 in 2020. The other seven years contribute none.
2. Require at least two complete years per country. Fourteen countries have four years each and Russia has three. India, Indonesia, Saudi Arabia and China lack the homicide series. A missing rate must stay missing. India’s under-five mortality trend is still visible for all eleven years.
3. Within each of the 15 eligible countries, average each measure across its complete years. For education, use 100 × (value − minimum) / (maximum − minimum). For mortality and homicide, use 100 minus that score. All reference ranges come from these 15 country averages. Combine the two mortality scores with equal weights. The final index is the mean of survival, education and protection.
4. The research question checks whether under-five mortality falls below the median while schooling and homicide both exceed their medians. No country meets all three conditions. Change just the first comparison to “at or below” and Canada qualifies. Its under-five mortality rate equals the median, 0.5325 per 100 live births. This is a sensitivity check. The live dashboard keeps the original strict comparison.

Only four years contribute complete observations. The index is relative to this sample and uses homicide as a narrow proxy for protection. The downloadable panel does not specify the exact homicide age band or vintage for every series.

### 01 · Estimated sales in five villages

The field team covered 61 Agadgaon households. The five-village analysis uses 187 households. In the private workbook, `field.py` takes the household code and village from Block 1. It removes spaces at the edges of codes and standardises case. It checks each crop against the second sheet of crop details. Each growing household enters the count once per crop.

The crop sets contain 135 onion and 160 soyabean households, with 125 in both. The raw match produced 122. Subtracting the intersection gives 10 onion only and 35 soyabean only. Another 17 grew neither. “Only” refers to this pair of crops.

**What was measured.** In Block 3.1, column G calculates rupees per kg by dividing F by E. That is why the calculation treats F as an amount already, adds by-product amount N and avoids multiplying F by quantity again. The price collection method is unknown. Amounts are gross estimated sales in rupees before costs. One lakh equals 100,000 rupees. One onion amount is missing. Zeros are retained, including two records per crop with positive quantities but zero main amounts.

- `crops.csv` provides sums of main and by-product amounts, top-five sums, medians and rank-weighted sums. The means divide by the number with amounts, 134 and 160. A median is the middle amount, averaging the two central amounts for an even count.
- In the sorted amounts, rank 1 is the smallest. Let S be total sales, W the sum of each amount multiplied by its ascending rank, and n the number of records. The uncorrected Gini equals 2W / (nS) − (n + 1) / n. A crop can have a high mean and a much lower median when a few households sell large amounts.
- Each crop loses its own five largest observations in the sensitivity check. These need not be the same households. Recalculate the ratio from rupees before rounding to lakh.
- `comparison.csv` counts 124 complete pairs. Among them, 76 favour onion, 41 favour soyabean and seven tie. The sign test drops ties, adds the fair-coin probabilities for 0 through 41 successes out of 117 and doubles the result. It uses direction, not the size of the sales difference.
- The Mann–Whitney comparison uses only distinct onion-only and soyabean-only households. SciPy computes the onion rank statistic U. The aggregate script centres U at half the product of group sizes, adjusts its variance for equal ranks and uses a half-unit continuity correction. Its two-sided normal approximation gives p ≈ 0.107. This compares two different groups. It does not contradict the within-household sign test. Shared village conditions can violate independence in either test.

### 02 · The proposed retail pilot

`pilot.csv` transcribes the team model. The benchmark is ₹1.30 lakh crore. A 10% target implies ₹13,000 crore per year. Spread over an illustrative 800,000 active outlets and 52 weeks, that gives ₹3,125 of weekly retail sales per outlet. Existing store sales and the product mix are missing. The target alone cannot determine extra packs.

The model assumes ₹68 realised per pack less ₹45, ₹7 and ₹4 in variable costs. At a contribution of ₹12, 200 test stores × 13 weeks × 22 extra packs produce ₹686,400 before ₹600,000 of fixed costs. Comparison stores provide a baseline and add no incremental packs to the model. Net contribution is ₹86,400. Reducing contribution by ₹2 costs ₹114,400, taking the result to −₹28,000. Divide fixed cost by contribution and 2,600 store-weeks to find the weekly break-even lift. The grid covers every integer from 14 to 30 packs and ₹8 to ₹14. The graphic labels alternate pack counts. The expandable table and CSV cover all 119 combinations.

The suggested design compares changes within matched pairs of stores. Under an independent-pair normal approximation, (1.960 + 0.842) / √200 ≈ 0.198. This is the detectable difference in units of the standard deviation of paired changes at two-sided 5% significance and 80% power. The sales history needed for a pack threshold is unavailable. No trial results are claimed.

### 03 · Satellite detections

`fire.py` reads the first polygon and following detection placemarks in the supplied project KMZ, or a pre-clipped FIRMS CSV containing the same 704 records. The CSV option keeps the existing outline. Neither path clips a national extract. The file uses MODIS Terra and Aqua, acquisition year 2025, version 61.03. Count UTC acquisition months. Keep repeat passes. Group by month and integer confidence in `confidence.csv`. Sum values at or above 0, 30 or 80 to reproduce the three columns in `arunachal_modis_monthly.csv`.

December plus January, February and March in the same calendar year give 77 + 164 + 28 + 220 = 489. March through May gives 220 + 83 + 20 = 323. The two windows answer different questions. A separate pass over the same fire may generate a second detection. These are pixel observations, with no burned-area estimate.

For the map, round down the longitude and latitude multiplied by ten, then plot the centre of each occupied 0.1° cell. The 227 cells sum to 704 detections. The legend groups counts of 1–2, 3–7 and 8 or more. The outline is simplified from the KMZ. The local display uses longitude and latitude with a cosine adjustment for 28° N. The north arrow and approximate 100 km scale apply to the main panel. The small coastline inset indicates location only.

### 04 · National time-use estimates

`time_use.csv` contains four national rows from MoSPI’s 2024 Time Use Survey, Tables 1 and 2, for people aged six and above. For a group, the approximate mean including zeroes is the share participating multiplied by mean minutes among participants. The female minus male domestic gap changes from 289 − 88 = 201 to 235.535 − 23.848 = 211.687 minutes. The equivalent care gap changes from 137 − 75 = 62 to 46.580 − 13.425 = 33.155 minutes. The national tables use rounded inputs. Extra decimals show the calculation, not survey precision.

### 05 · Livestock and recorded milk sales

`field.py` keeps 187 valid household codes with a village from 188 roster entries. It matches 180 distinct codes in Block 4, of which 142 have a positive animal count. Seven unmatched households remain missing. Among the 142, it counts each household with positive milk quantity sold in Block 4.1 once. This yields 64. Adding a positive price condition leaves 63. One other seller lacked a matching positive stock count. The timing of the sale relative to a financial shock is unknown. The test therefore concerns recorded sales, not protection from a shock.

### Appendix · Fictional monitoring register

Each fictional learner has eight sessions. The rule flags strictly fewer than six attended sessions. L03 and L08 attended six. L12 attended eight. Four records trigger a call and only L05 remains open. Toggling the checkbox changes the displayed follow-up rate, leaving attendance at 75/96. Reload to reset.

## Script guide

| File | How it works |
|---|---|
| scripts/field.py | Reads the private workbook in sheet order. Normalises codes, cross-checks membership, computes ranked statistics, and writes four aggregate CSVs. |
| scripts/fire.py | Counts the supplied spatial subset by month, confidence and grid cell. Simplifies the outer ring when a KMZ is supplied. |
| scripts/check_results.py | Reads the CSVs, recomputes the claims, and stops if a result disagrees with this edition. |
| scripts/charts.py | Converts values to SVG coordinates, labels and accessible descriptions. Each chart function returns a complete SVG. |
| scripts/content.py | Assembles the case text, tables, control labels and file references. |
| scripts/build.py | In the full kit, exports the pilot grid, checks results, builds eight static pages and packs public evidence. |
| scripts/print_book.py | In the full kit, lays out the pages, embeds fonts, produces tagged PDFs and renders the sharing image. |
| site/assets/interact.js | In the full kit, listens to the controls. Recalculates contribution, chooses a confidence chart or changes one fictional status. |
| tests.py | In the full kit, compares the built pages with the source, validates links and tables, and optionally inspects fonts and PDFs. |

To export all eleven charts, including every monthly confidence setting, run `python scripts/export_charts.py`. It substitutes the light colours for CSS variables and creates a `charts` folder. Standalone charts use the viewer’s available fonts. For the bundled rupee fonts, view the HTML or PDF.

## Sources and permissions

- G20 Child Observatory, supplied R Shiny project by Abhimanyu Singh. The four core series come from [Our World in Data](https://ourworldindata.org/). Two depression series in the wider dashboard come from [IHME Global Burden of Disease](https://www.healthdata.org/research-analysis/gbd). They do not enter the index. Follow the original providers’ terms for reuse.
- MoSPI, [Time Use Survey 2024, published 25 February 2025](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2106113). Credit the ministry and retain the table definitions. Check the [ministry’s policy](https://www.mospi.gov.in/CopyrightPolicy) for further reuse.
- NASA FIRMS, [MODIS active fire field definitions](https://firms.modaps.eosdis.nasa.gov/content/descriptions/FIRMS_MODIS_Firehotspots.html). We acknowledge use of data and imagery from NASA’s Fire Information for Resource Management System (FIRMS), part of NASA’s Earth Science Data and Information System (ESDIS). Retain attribution and check the [Earthdata guidance](https://forum.earthdata.nasa.gov/viewtopic.php?t=5184) for the product used.
- The project outline credits Survey of India / Esri India. Its edition and redistribution terms remain to be confirmed. The inset uses Natural Earth through world-atlas. The applicable world-atlas notice is included. The map is schematic and is unsuitable for administrative decisions.
- TISS Rural Immersion Programme, cleaned survey workbook and group case. Only aggregates are included. The household records and original case materials remain private.
- Team Aigeners, Chitale Bandhu case model, slides 3, 11 and 14. The [public event listing](https://api.unstop.com/competitions/smart-tank-50-national-case-competition-flame-university-pune-1757615) supports the event and registration count. The placing comes from the candidate’s CV.
- The education register is fictional. The MIT licence applies to the code. It grants no additional rights to third-party data, maps, fonts, personal documents or competition materials.
