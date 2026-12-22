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

## Crawl Evidence Exports

- [Internal HTML Crawl Export](oak-elm-organic-internal_all.csv)
- [10 Dec All Inlinks Export](oak-elm-organic-recovery-all_inlinks.csv)
- [10 Dec Re-run All Inlinks Export](oak-elm-organic-recovery-10-Dec-2-all_inlinks.csv)


Task 2 evidence summary
50 simulated legacy paths were tested against the current Vercel host: 31 returned HTTP 404 and 19 returned HTTP 403; no redirects were observed.

Because this is a simulated migration and the original legacy host does not exist, these results describe tests against the current Vercel host only. They are not verified historical responses from a former domain.

Individual legacy URL paths, observed HTTP status codes, and crawl row references are documented in the Task 2 Diagnosis file under "Individual Legacy URL Test Evidence".

Internal Crawl and Orphan-Page Findings

Twelve blog URLs were selected for orphan-page investigation.

Confirmed orphan

URL: "/blog/oak-furniture-care-basics/"

Evidence: Internal_38, row 47:

- HTTP Status: 200 OK
- Indexability: Indexable
- Inlinks: 0
- Unique Inlinks: 0
- Outlinks: 7
- Unique Outlinks: 6

Diagnosis: This page is accessible and indexable but has no incoming internal links in the recorded crawl. It is therefore a confirmed orphan in this crawl.

Remaining eleven orphan candidates

The other eleven URLs were investigated using the available crawl exports and spreadsheet searches. However, individual status, indexability, Inlinks, and Unique Inlinks evidence has not yet been recorded for each page.

They are therefore classified as orphan candidates, not individually confirmed orphans.

Conclusion: The current evidence confirms one orphan page and identifies eleven additional candidates requiring page-level crawl-metric verification.
One page-level orphan is confirmed from captured crawl metrics: /blog/oak-furniture-care-basics/ (Internal_38 row 47; HTTP 200; indexable; Inlinks 0; Unique Inlinks 0; Outlinks 7; Unique Outlinks 6).
Eleven additional blog URLs remain orphan candidates until their individual crawl metrics are captured. See Task 2 Diagnosis for the list and evidence requirements.

Task 3 – Redirect and Index Coverage Audit

The fresh List Mode retest of all 50 simulated legacy URLs was completed on 19 December 2026 against the current Vercel practice host.

- 50 legacy URLs tested
- 31 returned HTTP 404
- 19 returned HTTP 403
- 0 redirects (3xx) observed

The 404 and 403 results are reported separately. A sampled 403 response included "X-Vercel-Mitigated: deny", identifying a Vercel mitigation block rather than proving that the requested page exists. The original legacy host does not exist, so these are current-host test results for simulated legacy paths, not verified historical responses from a former website.

The 50 sitemap URLs returned HTTP 200 and were classified as Indexable in Screaming Frog's sitemap List Mode crawl. All 50 had self-referencing canonicals. The validated Behind the Search checker reported all 50 as indexed; this is checker-reported status and has not been independently verified through Google Search Console.

Internal Link / Orphan Audit

Twelve blog pages were identified with zero recorded incoming internal links. The 11 pages missing from the standard Internal HTML crawl were also absent as Destination URLs in the New10Dec2 All Inlinks export. Each had zero recorded Inlinks and zero Unique Inlinks. The twelfth page, "/blog/oak-furniture-care-basics/", additionally appears in Internal_38 at row 47 with HTTP 200, Indexable status, Inlinks 0 and Unique Inlinks 0.

All 12 pages should receive relevant contextual internal links from suitable category and related blog pages. They should remain in the XML sitemap because they are live, indexable pages.
