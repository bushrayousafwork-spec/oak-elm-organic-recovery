Task 2 – SEO Migration Diagnosis

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration
Website: https://oak-elm-organic-recovery.vercel.app/
Audit Date: 16 December 2026
Crawl Tool: Screaming Frog SEO Spider v25.2

1. Project Scope

Oak & Elm Furniture is a fictional furniture e-commerce website created for SEO migration recovery practice.

The project uses simulated data. No original client website, legacy domain, or client account exists.

The audit covers:

- Comparison of 50 mapped new URLs against the XML sitemap.
- Standard Spider crawl discovery.
- Testing of constructed legacy URL paths on the current Vercel host.
- Internal link and orphan-page analysis.

2. URL Map and Sitemap Comparison

Metric| Result
Total mapped new URLs| 50
Sitemap URLs| 50
New URLs matching sitemap| 50
New URL mismatches| 0
Missing new destination URLs| 0

All 50 full new URLs generated from the "URL_Map" tab matched the URLs in the "sitemap" tab.

Diagnosis: No URL mapping mismatch or missing mapped destination was identified.

Evidence: "URL_Map" columns I and J, compared with "sitemap" column A.

3. Standard Crawl and Orphan Pages

The standard Spider crawl discovered 38 HTML URLs, compared with 50 URLs in the sitemap.

Further checks identified 12 sitemap URLs that were not discovered by the standard Spider crawl.

All 12 pages were manually checked and found to be:

- Live and returning HTTP 200.
- Indexable.
- Self-referencing canonical.
- Included in the XML sitemap.
- Without incoming internal links in the All Inlinks export.

Diagnosis: These 12 pages are orphan blog pages, not missing or broken destination pages.

They represent 24% of the 50 sitemap URLs.

Evidence: "Internal_38", "Orphan_Audit", and the All Inlinks exports.

4. Constructed Legacy URL Test

The URL map contains 50 simulated legacy URL paths. Since no original legacy domain exists, these paths were tested by appending them to the current Vercel domain.

The current-host List Mode test returned:

Test Result| Count
Constructed legacy URLs tested| 50
HTTP 404 responses| 33
HTTP 403 responses| 17
HTTP 3xx redirects observed| 0

The 33 HTTP 404 responses indicate that those constructed paths were not found on the current host.

The 17 HTTP 403 responses indicate that the current host refused those requests. A server or crawler restriction cannot be ruled out.

Important scope limitation: These results describe responses from the current Vercel host only. They do not establish the redirect behaviour of an original legacy website. No original legacy host was available for testing.

Therefore, the 33 HTTP 404 and 17 HTTP 403 responses are reported separately and are not treated as confirmed migration failures.

Evidence: "Crawl_Export" tab, Address and Status Code columns.

5. Current Website HTTP Status

The standard Spider crawl identified 38 HTML URLs, all returning successful 2xx responses. The 12 additional sitemap pages were also manually checked and returned HTTP 200.

No current-site HTTP error was identified in these checks.

6. Final Diagnosis and Recommendation

The audit confirmed the following:

1. All 50 mapped new URLs match the XML sitemap.
2. No new URL mismatch was identified.
3. No missing mapped new destination was identified.
4. Twelve live blog pages are orphan pages with no incoming internal links.
5. The constructed legacy URL test returned 33 HTTP 404 and 17 HTTP 403 responses on the current Vercel host. These results cannot confirm historical migration redirect failures.

Primary recommendation: Add relevant contextual internal links to the 12 orphan blog pages from suitable category pages, journal pages, and related content.

7. Supporting Workbook and Evidence

The supporting Google Sheets workbook contains the URL map, sitemap comparison, crawl exports, orphan-page audit, flagged gaps, missing-page checks, and audit summary.

The workbook will be provided as an accessible Excel file in the project repository, with a link added to the README.