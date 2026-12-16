Oak & Elm Furniture – SEO Migration Diagnosis

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration
Website: https://oak-elm-organic-recovery.vercel.app/
Audit Date: December 2026
Crawl Tool: Screaming Frog SEO Spider 25.2

1. Audit Objective

The purpose of this audit is to identify missing pages, HTTP error pages, URL mismatches and orphan pages following the simulated website migration.

The live website is treated as the source of truth. Crawl findings are verified against the actual pages before being classified as issues.

2. Audit Scope

- XML sitemap URLs: 50
- Standard Spider crawl HTML URLs: 38
- Sitemap-based audit and All Inlinks export using Screaming Frog 25.2
- Old-to-new URL migration map containing 50 URL mappings
- List Mode crawl of all 50 legacy URLs
- Browser verification of all 50 legacy URLs
- Live page status, indexability and canonical checks

3. Executive Summary

Finding Category| Count| Status
Orphan blog pages| 12| Verified
Confirmed missing new pages| 0| Verified
Legacy URLs returning 404| 33| Browser verified
Legacy URLs returning 403| 17| Browser verified
Legacy URLs without redirects| 50| Verified
Total legacy URLs tested| 50| Complete

Important: The 50 error responses and 50 missing-redirect findings refer to the same set of legacy URLs. They are different diagnostic measurements, not 100 unique URLs.

4. Finding 1 – Orphan Blog Pages

Affected pages: 12 out of 50 sitemap URLs (24%).

Evidence

- All 12 URLs are included in the XML sitemap.
- All 12 pages return HTTP 200 OK.
- All 12 pages are marked Indexable.
- All 12 have self-referencing canonical URLs.
- Each URL returned zero matching destination records in the Screaming Frog 25.2 All Inlinks export.
- The Journal page does not link to any of these 12 articles.

Affected URLs

1. https://oak-elm-organic-recovery.vercel.app/blog/comfortable-home-office/
2. https://oak-elm-organic-recovery.vercel.app/blog/guide-to-sofa-fabrics/
3. https://oak-elm-organic-recovery.vercel.app/blog/dining-table-size-guide/
4. https://oak-elm-organic-recovery.vercel.app/blog/bookcase-styling-beginners/
5. https://oak-elm-organic-recovery.vercel.app/blog/measure-room-before-buying/
6. https://oak-elm-organic-recovery.vercel.app/blog/oak-furniture-care-basics/
7. https://oak-elm-organic-recovery.vercel.app/blog/open-plan-furniture-layout/
8. https://oak-elm-organic-recovery.vercel.app/blog/practical-entryway-storage/
9. https://oak-elm-organic-recovery.vercel.app/blog/small-bedroom-storage-ideas/
10. https://oak-elm-organic-recovery.vercel.app/blog/small-patio-furniture-guide/
11. https://oak-elm-organic-recovery.vercel.app/blog/style-a-coffee-table/
12. https://oak-elm-organic-recovery.vercel.app/blog/wood-finishes-explained/

Diagnosis

These 12 blog pages are accessible and indexable, but no incoming internal links were recorded for them in the audited All Inlinks export. They are classified as orphan pages based on the available crawl evidence.

Recommended Action

Add relevant contextual internal links from the Journal page and related blog or category pages. Re-crawl the website after implementation to confirm that incoming internal links are discovered.

5. Finding 2 – Missing Pages

Confirmed missing new pages: 0.

Evidence

- The XML sitemap contains 50 expected new URLs.
- The standard Spider crawl discovered 38 HTML URLs.
- The remaining 12 URLs were investigated separately.
- All 12 were manually opened and returned HTTP 200 OK.
- All 12 were included in the sitemap and marked Indexable.

Diagnosis

No confirmed missing new destination pages were identified among the 50 mapped URLs.

The 12 URLs absent from the standard Spider crawl are orphan pages, not missing pages.

6. Finding 3 – HTTP Error Pages

Total legacy URLs returning HTTP errors: 50.

The 50 legacy URLs from the URL migration map were tested using Screaming Frog List Mode in version 25.2. All 50 URLs were also opened individually in a browser to verify their responses.

Results

HTTP Status| Count| Browser Result
404 Not Found| 33| Page does not exist
403 Forbidden| 17| This request was blocked
Total| 50| Verified

Evidence

- Screaming Frog List Mode crawl export.
- Address and Status Code records in the Crawl_Export worksheet.
- Individual browser verification of all 50 URLs.
- No 3xx redirect responses were recorded.

Diagnosis

33 legacy URLs return HTTP 404 Not Found, while 17 return HTTP 403 Forbidden.

The 404 responses indicate that the requested legacy paths do not exist on the current deployment. The 403 responses indicate that requests to those URLs are blocked.

These findings apply to the tested legacy URL set, not to the 50 mapped new destination pages.

7. Finding 4 – URL Mismatches and Missing Redirects

Affected legacy URL mappings: 50 out of 50.

Evidence

- The URL_Map worksheet contains 50 old-to-new URL mappings.
- All 50 legacy URLs were tested in Screaming Frog List Mode.
- All 50 were individually checked in a browser.
- 33 legacy URLs returned HTTP 404.
- 17 legacy URLs returned HTTP 403.
- No 3xx redirect responses were recorded.
- The Redirect URL field was blank for all 50 tested URLs.
- The mapped new destination URLs were verified separately as existing pages.

Diagnosis

None of the 50 tested legacy URLs redirected to its corresponding mapped new destination.

This represents a missing-redirect issue across the tested legacy URL set. The expected new destination URLs exist, but requests to their corresponding legacy URLs do not reach those destinations through redirects.

Recommended Action

Implement appropriate permanent redirects from each legacy URL to its corresponding new destination URL.

After implementation, re-test the old URLs using Screaming Frog List Mode and confirm that each returns the expected 301 redirect and reaches the correct destination.

8. Evidence and Deliverables

The audit evidence is maintained in the project spreadsheet and repository.

- URL_Map worksheet: 50 old-to-new URL mappings.
- Crawl_Export worksheet: List Mode crawl records for the 50 legacy URLs, including addresses and status codes.
- Flagged_Gaps worksheet: Error and URL mismatch findings with crawl evidence.
- Orphan_Audit worksheet: 12 verified orphan blog pages.
- Internal_38 worksheet: Standard Spider crawl export.
- Sitemap-based audit and All Inlinks exports.
- Browser verification of all 50 legacy URLs.

9. Audit Limitations

The 38 HTML URLs found in the standard Spider crawl and the 50 URLs listed in the XML sitemap are different discovery totals. This difference is not automatically evidence of 12 missing pages.

The 12 URLs absent from the standard Spider crawl were separately verified as live, indexable and included in the sitemap. They are classified as orphan pages based on the available internal-link evidence.

The earlier 443 versus 297 All Inlinks export difference is a separate internal-linking investigation and is not treated as URL migration failure.

The 403 responses indicate blocked requests and should not be interpreted as confirmed missing pages.

10. Final Diagnosis and Priority Actions

The audit identified three main issues:

1. Orphan internal linking: 12 live and indexable blog pages have no recorded incoming internal links.
2. Legacy HTTP errors: 33 legacy URLs return 404 and 17 return 403.
3. Missing redirects: All 50 tested legacy URLs lack a recorded redirect to their mapped new destinations.

No confirmed missing new destination pages were identified among the 50 mapped URLs.

Recommended Priority

1. Implement and verify the 50 legacy-to-new URL redirects.
2. Review the 17 blocked legacy URL requests and investigate their 403 responses.
3. Add contextual internal links to the 12 orphan blog pages.
4. Re-crawl the website and verify status codes, redirect destinations and internal-link discovery.

Audit Status: Diagnosis completed with crawl evidence and browser verification. Implementation and post-fix validation remain future actions.