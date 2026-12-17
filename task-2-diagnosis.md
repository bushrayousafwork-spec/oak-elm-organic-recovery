Task 2 – SEO Migration Diagnosis

Project: Oak & Elm Furniture – Organic Recovery Plan After a Website Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Diagnosis update: 17 December 2026

1. Scope and method

This is a simulated furniture-store migration exercise. The original legacy host/domain does not exist. The legacy URLs in the URL map are simulated paths, so requests made to those paths on the current Vercel host cannot establish the historical HTTP status or redirect behaviour of a former website.

The diagnosis uses the supplied Screaming Frog workbook exports and the user's browser checks. The supporting workbook is Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx.

2. Legacy-path test results

The 50 simulated legacy paths were tested against the current Vercel host:

Observed result on current Vercel host
Count
HTTP 404
33
HTTP 403
17
Redirects observed
0
Total tested
50

Interpretation: These are current-host test results only. They must not be described as verified historical responses from the original/previous domain. The individual URL and observed status should be retained in the workbook's Crawl_Export sheet / page-level evidence table.

3. Internal crawl and orphan-page diagnosis

The Internal_38 crawl contains 38 discovered URLs (reported crawl rows 2–39 in the original sheet). The following 12 blog URLs were identified for orphan-page investigation:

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

Confirmed page-level evidence captured

Page

Crawl evidence

Diagnosis

/blog/oak-furniture-care-basics/

Internal_38 row 47; HTTP 200; Status OK; Indexable; Inlinks 0; Unique Inlinks 0; Outlinks 7; Unique Outlinks 6. User also reports this URL was not found in New10Dec and New10Dec2.

Confirmed orphan in this crawl: the page is accessible and indexable, links outward, but has zero incoming internal links.

Remaining orphan candidates – evidence still to complete

For the other 11 URLs, the user reports no matches in the relevant Excel searches. A missing URL in a search/export is useful evidence, but the final page-level diagnosis should also record each page's crawl status, indexability, and Inlinks / Unique Inlinks values from the source crawl. Until those individual values are captured, keep these pages labelled orphan candidates, not individually confirmed orphan pages.

4. Important distinction: inbound vs outbound links

A page can link out to other pages and still be an orphan. Outlinks count links leaving the page; Inlinks count links pointing into it. Orphan status is based on the absence of incoming internal links, not the absence of outgoing links.

5. Supporting evidence and deliverables
6. 
Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx – working audit workbook and update log.

internal_all.csv – original Screaming Frog Internal HTML export (to be exported from Screaming Frog and committed to the repository).

inlinks-all.csv – original Screaming Frog All Inlinks export (to be exported and committed).

10-Dec-2.csv – original Screaming Frog All Inlinks re-crawl export (to be exported and committed).

Do not create substitute CSVs from workbook tabs and label them as original Screaming Frog exports. Add the CSV links below only after the actual exports have been uploaded to GitHub.

8. Outstanding evidence before final sign-off
 
9. Capture the page-level status, indexability, Inlinks, and Unique Inlinks values for the remaining 11 orphan candidates.
Ensure the workbook lists each of the 50 tested legacy paths with its observed current-host status (33 HTTP 404 and 17 HTTP 403).
Export and upload the three original Screaming Frog CSV files.
Add the committed CSV links to the repository README.

11. Conclusion

The current evidence establishes one page-level confirmed orphan (/blog/oak-furniture-care-basics/) and 11 additional orphan candidates requiring individual crawl-metric confirmation. The 50 legacy-path checks show 33 HTTP 404 and 17 HTTP 403 responses on the current Vercel host, with no redirects observed; these results are limited by the simulated migration's lack of an original legacy host.
