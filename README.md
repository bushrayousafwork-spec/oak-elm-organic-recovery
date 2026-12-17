Oak & Elm Furniture – Task 2 SEO Migration Diagnosis

Project

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Task 2 – Crawl and URL-diff diagnosis

The Task 2 workbook contains the URL map, crawl comparison, legacy-path test results, and internal-link audit.

Key findings
Legacy-path test: 50 simulated legacy paths were tested against the current Vercel host. 33 returned HTTP 404 and 17 returned HTTP 403. No redirects were observed during these tests.

Important scope limitation: The original legacy host/domain is not available because this is a simulated migration exercise. Therefore, the 404/403 results describe requests made to the current Vercel host using the simulated legacy paths. They must not be presented as verified historical status codes from the former website.

Internal-link audit: 12 blog URLs are being investigated as orphan candidates because they were not found in the relevant All Inlinks exports / crawl checks.

Confirmed page-level orphan evidence: /blog/oak-furniture-care-basics/ appears in Internal_38 at row 47 with HTTP 200, status OK, indexable, Inlinks 0, Unique Inlinks 0, Outlinks 7, and Unique Outlinks 6. This page links outward but receives no incoming links in that crawl.

Other orphan candidates: The remaining blog URLs should be reported with their individual crawl-row / inlinks evidence once captured from the source exports. A missing search result alone is not a substitute for a page-level inlinks value.

Orphan URLs under review

/blog/comfortable-home-office/
/blog/guide-to-sofa-fabrics/
/blog/dining-table-size-guide/
/blog/bookcase-styling-beginners/
/blog/measure-room-before-buying/
/blog/oak-furniture-care-basics/
/blog/open-plan-furniture-layout/
/blog/practical-entryway-storage/
/blog/small-bedroom-storage-ideas/
/blog/small-patio-furniture-guide/
/blog/style-a-coffee-table/
/blog/wood-finishes-explained/

Evidence files

Upload the original Screaming Frog CSV exports to the repository and then add links here:

internal_all.csv – Internal HTML crawl export.
all_inlinks.csv – All Inlinks export from the 10 Dec crawl.
10-Dec-2.csv – All Inlinks export from the re-run crawl.

Also include:

Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx – Updated diagnosis workbook.

Only link CSV files after exporting the actual files from Screaming Frog and committing them to GitHub. Do not recreate CSVs from workbook tabs and label them as original crawler exports.

Recommended next action

Review the 12 orphan candidates against the original crawl exports and record each page's HTTP status, indexability, Inlinks count, and source evidence. Add individual legacy-path rows (URL + observed status) to the diagnosis so the 33 HTTP 404 and 17 HTTP 403 results are auditable.
