Task 2 – SEO Migration Diagnosis

Project: Oak & Elm Furniture – Organic Recovery Plan After a Website Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Diagnosis update: 22 December 2026

1. Scope and Method

This is a simulated furniture-store migration exercise. The original legacy host/domain does not exist. The legacy URLs in the URL map are simulated paths, so requests made to those paths on the current Vercel host cannot establish the historical HTTP status or redirect behaviour of a former website.

The diagnosis uses the supplied Screaming Frog workbook exports, spreadsheet checks, and browser tests.

Supporting workbook: "Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx"

2. Legacy-Path Test Results

A total of 50 simulated legacy URL paths were tested against the current Vercel host.

Observed result| Count
HTTP 404| 33
HTTP 403| 17
Redirects observed| 0
Total tested| 50

The individual tested URL paths and their observed responses are recorded in the workbook's "Crawl_Export" sheet.

Interpretation: These results describe responses from the current Vercel practice host only. They do not establish historical responses from the simulated former website. No redirects were observed during this test.

3. Internal Crawl and Orphan-Page Findings

Twelve blog URLs were selected for orphan-page investigation. Individual crawl metrics were checked for all twelve URLs.

Result: All 12 pages are confirmed orphans in the recorded crawl evidence.

The following metrics were recorded for each of the twelve pages:

- HTTP Status: 200 OK
- Indexability: Indexable
- Inlinks: 0
- Unique Inlinks: 0
- Outlinks: 7
- Unique Outlinks: 6

The page "/blog/oak-furniture-care-basics/" was also identified in the earlier "Internal_38" crawl, row 47, with the same metrics.

Diagnosis: Each page is accessible and indexable but has zero incoming internal links in the recorded crawl evidence. Therefore, all twelve pages are classified as confirmed orphan pages.

The fact that some pages do not appear in the "Internal_38", "10-Dec", or "10-Dec-2" URL lists does not by itself establish their orphan status. Their individual zero-Inlink metrics provide the page-level evidence for this classification.

4. Important Distinction: Inlinks vs. Outlinks

A page can link out to other pages and still be an orphan.

- Inlinks count internal links pointing into a page.
- Outlinks count links leaving that page.

Orphan status is based on the absence of incoming internal links, not the absence of outgoing links.

Therefore, the twelve pages can have seven Outlinks and six Unique Outlinks while still being confirmed orphans because their Inlinks and Unique Inlinks are zero.

5. Supporting Evidence and Deliverables

The following original Screaming Frog exports support the crawl diagnosis:

1. "oak-elm-organic-internal_all.csv" – original Screaming Frog Internal export.
2. "oak-elm-organic-recovery-all_inlinks.csv" – original Screaming Frog All Inlinks export.
3. "oak-elm-organic-recovery-10-Dec-2-all_inlinks.csv" – 10 December re-crawl All Inlinks export.
4. "Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx" – working audit workbook containing the crawl evidence, legacy URL test results, orphan audit, and update log.

The original CSV exports should be linked only to their actual committed GitHub files. Workbook-derived substitute CSVs must not be presented as original Screaming Frog exports.

6. Diagnosis Summary

The Task 2 investigation identified two main issues:

Legacy-path response issue: The 50 simulated legacy paths returned 33 HTTP 404 responses and 17 HTTP 403 responses on the current Vercel host. No redirects were observed. These results are limited to the current practice host and are not historical legacy-domain evidence.

Internal-linking issue: All twelve investigated blog pages have HTTP 200 status, are indexable, and have zero Inlinks and zero Unique Inlinks. They are therefore confirmed orphan pages in the recorded crawl evidence.

7. Conclusion

The Task 2 diagnosis identifies twelve confirmed orphan blog pages, each with zero incoming internal links despite being accessible and indexable. These pages need relevant contextual internal links to improve their discoverability within the site.

The legacy-path test recorded 33 HTTP 404 responses, 17 HTTP 403 responses, and zero observed redirects across 50 simulated legacy paths tested against the current Vercel host. Because the original legacy host does not exist, these findings must not be represented as verified historical migration responses.

Together, the crawl and URL testing provide the diagnosis evidence for the subsequent migration recovery and prioritised fix work.
