Oak & Elm Furniture – SEO Migration Recovery Project

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Task 1 – Build the simulated site and URL map
Task 1 deliverables include the simulated furniture website, old-to-new URL map, and dated SEO baseline.
Task 2 – Crawl and URL-diff diagnosis
Task 2 findings, methodology, limitations, and outstanding evidence are documented here:

Task 2 Diagnosis
[Task 2 Diagnosis](task-2-diagnosis.md)
Updated Task 2 Diagnosis Workbook

Crawl evidence exports
The following original Screaming Frog CSV exports should be committed to the repository and linked here after export:

internal_all.csv – Internal HTML crawl export.
all_inlinks.csv – All Inlinks export from the 10 Dec crawl.
10-Dec-2.csv – All Inlinks export from the re-run crawl.

These CSV links will work once the actual export files are uploaded to the repository. Do not create replacement CSVs from workbook tabs and present them as original Screaming Frog exports.

Task 2 evidence summary
50 simulated legacy paths were tested against the current Vercel host: 33 returned HTTP 404 and 17 returned HTTP 403; no redirects were observed.

Because this is a simulated migration and the original legacy host does not exist, these results describe tests against the current Vercel host only. They are not verified historical responses from a former domain.
One page-level orphan is confirmed from captured crawl metrics: /blog/oak-furniture-care-basics/ (Internal_38 row 47; HTTP 200; indexable; Inlinks 0; Unique Inlinks 0; Outlinks 7; Unique Outlinks 6).
Eleven additional blog URLs remain orphan candidates until their individual crawl metrics are captured. See Task 2 Diagnosis for the list and evidence requirements.
