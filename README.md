# Abhimanyu Singh · Research and data analysis

**17 December 2026 · TISS Mumbai**

Open [the homepage](site/index.html) or [the eight-page portfolio](site/Abhimanyu_Singh_Research_Portfolio.pdf). The [one-page CV](site/Abhimanyu_Singh_CV.pdf) is also the last page of the portfolio. The public site needs no build system, framework, account, external fonts or analytics. Only the contents of `site/` are intended for static hosting.

## A five-minute review

Start with the [live G20 Child Observatory](https://abhimanyusingh.shinyapps.io/g20-child-observatory/) and its [local case study](site/g20.html). Abhimanyu Singh built the original R Shiny dashboard independently. The dashboard link and the QR code on page 2 open the app directly on shinyapps.io. Choose “Explore the Observatory” and open “Data & Methodology” for definitions. The four-measure panel is in `data/g20_core.csv`. The rest of this kit can be inspected offline.

1. [Field research](site/field.html) gives the sales distribution, the five-village counts and two tests for different groups. Check the aggregate calculations in [METHODS.md](METHODS.md).
2. [Pilot](site/pilot.html) starts with 22 additional packs. Lower contribution from ₹12 to ₹10, then open the full table. It contains 119 scenarios.
3. [Fire detections](site/fire.html) shows how often March leads as confidence thresholds rise. The confidence CSV contains sufficient counts to repeat that comparison.
4. [Time use](site/time.html) compares the effect of including people who reported no time in the activity.
5. [Livestock](site/livestock.html) tracks the denominator from survey roster to recorded milk sales. [The appendix](site/tools.html) uses entirely fictional attendance data.

## File tree

```text
site/
  index.html  g20.html  field.html  pilot.html  fire.html  time.html  livestock.html  tools.html
  Abhimanyu_Singh_Research_Portfolio.pdf  Abhimanyu_Singh_CV.pdf
  assets/
    style.css  interact.js  mark.svg  preview.png
    DMSans400.woff2  DMSans700.woff2  Fraunces400.woff2
    DMSans_OFL.txt  Fraunces_OFL.txt
  evidence/
    Copies of all data CSVs, check_results.py, field.py and fire.py
  evidence.zip  robots.txt  sitemap.xml
data/
  context.csv  g20_core.csv  villages.csv  crops.csv  comparison.csv  livestock.csv
  pilot.csv  pilot_grid.csv  time_use.csv  education_records.csv
  arunachal_modis_monthly.csv  confidence.csv  fire_grid.csv
  coast.csv  outline.csv  WorldAtlas-LICENSE.txt
scripts/
  field.py  fire.py  check_results.py  charts.py  export_charts.py  content.py
  build.py  print_book.py  print.css  browser_checks.py
tests.py  METHODS.md  README.md  LICENSE
```

## Run and verify

Use Python 3.10 or later. Run from the folder that contains this README. Windows users can use `py` where the examples use `python`.

```sh
python scripts/check_results.py
python tests.py
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

The first two commands work offline with the standard library. The last one lets you visit the site at `http://127.0.0.1:8000/`. Stop the server with Ctrl+C. To rebuild the HTML, CSV exports, sharing metadata and evidence ZIP, use `python scripts/build.py`. The site reads the CSS and JavaScript directly from `site/assets/`. The renderer uses the checked CSV inputs and the text in `scripts/content.py`. Run `python scripts/export_charts.py` to export eleven standalone SVGs, including all confidence views.

### Optional checks and PDF regeneration

```sh
python -m pip install playwright pymupdf fonttools brotli reportlab
python -m playwright install chromium
python scripts/print_book.py
python tests.py
python scripts/browser_checks.py
```

The PDF script generates the dashboard QR code locally with ReportLab and creates the 1200 × 630 preview. It uses Chromium’s print tags. Inspect the new page breaks after changing text. Set `CHROME_BIN` only to use a local Chromium executable. To include automated accessibility checks in the browser test, set `AXE_JS` to the local file path of axe-core’s `axe.min.js`. No external service is needed at runtime.

### Re-extraction for authorised reviewers

The following commands overwrite aggregate CSVs. Use a separate working copy and keep original inputs outside the repository. The workbook reader expects the original sheet order and cached formula results. The map reader expects the 704-record project KMZ or an equivalent pre-clipped CSV.

```sh
python -m pip install openpyxl scipy
python scripts/field.py "../Final Cleaned Data.xlsx"
python scripts/fire.py "../Arunachal_Pradesh_Seasonal_Fires_2025.kmz"
python scripts/build.py
python scripts/print_book.py
python tests.py
```

The specific assertions protect this edition. If a later source changes a result, review the source and affected copy before updating a test. The public summaries allow calculation checks. They cannot authenticate an award or reconstruct individual household observations.

## Publication on GitHub Pages

1. Use an HTTPS origin that you control, preferably the www subdomain. Save it in `domain.txt` beside this README, without brackets or a trailing slash. Run `python scripts/build.py` followed by `python tests.py`. Without a configured origin, internal links work locally. The sitemap contains [MY DOMAIN], the site omits canonicals and the social image path stays relative.
2. Keep source on the main branch. Put the **contents** of `site/` at the root of a publishing branch, such as `gh-pages`. In Settings → Pages, choose **Deploy from a branch**, select that branch and **/(root)**, then save. A second copy of the source is unnecessary on the publishing branch.
3. Verify domain ownership in GitHub, set the www name in Pages settings, then create a www CNAME at your DNS provider pointing to the account’s default GitHub Pages host, without a repository path. Preserve GitHub’s CNAME file on subsequent releases. Once validation succeeds, enforce HTTPS and check the public preview, downloads, sitemap and mobile scores.

[GitHub Pages setup](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site) · [Custom domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)

## Verification in this edition

The checks covered 213 HTML resource or link references, eight pages, 12 populated tables, 19 inline SVGs, 43 portfolio PDF links and three CV links. The PDF checks cover the dashboard on pages 1, 2 and 8 and in the separate CV. The field and fire datasets were verified against the original workbook and KMZ in the earlier edition. The new dashboard calculations were checked against the original R output. The evidence ZIP reproduces the calculations from the included files and exports eleven standalone charts.

Earlier browser checks covered 360, 768 and 1280 CSS pixels, light and dark colours, reduced motion, keyboard interaction, the #pilot target, all 119 outputs, reset, three confidence views and the fictional call toggle. The selected axe-core 4.14.1 rules reported no violations on the tested mobile light/dark and desktop light views. These automated checks do not certify accessibility. The site and PDFs use DM Sans and Fraunces with U+20B9. The contact link is a mailto link. No email was sent.

## Data and licences

[MIT](LICENSE) covers the code. DM Sans and Fraunces ship with their SIL Open Font Licences. See [the sources section](METHODS.md#sources-and-permissions) for the MoSPI release and reuse policy, NASA FIRMS acknowledgement and product terms, map credits, and private fieldwork restrictions. Third-party datasets retain their own permissions. The source workbook, individual survey observations, original deck and raw map project are excluded.
