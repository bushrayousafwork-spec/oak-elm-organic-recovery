Task 2 – SEO Migration Diagnosis

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration
Website: https://oak-elm-organic-recovery.vercel.app/
Audit Date: 16 December 2026
Crawl Tool: Screaming Frog SEO Spider v25.2

1. Audit Scope

This is a fictional migration recovery practice project. The website and URL mapping were created using simulated data. No original client website, legacy domain, or client account exists.

The audit compared:

- 50 mapped new URLs in "URL_Map".
- 50 URLs in the XML sitemap.
- Standard Spider crawl results.
- Internal link data and orphan-page checks.
- Constructed legacy URL paths tested against the current Vercel host.

2. URL Mapping and Sitemap Validation

Metric| Result
Total mapped new URLs| 50
Total sitemap URLs| 50
Mapped URLs matching sitemap| 50
URLs not found in sitemap| 0
URL mismatches| 0

All 50 full new URLs from the URL map matched the URLs in the sitemap.

Diagnosis: No new URL mapping or sitemap mismatch was identified.

Evidence: "URL_Map", columns I and J, compared with "sitemap", column A.

3. Missing Pages from Standard Crawl Discovery

The standard Spider crawl discovered 38 HTML URLs, while the XML sitemap contains 50 URLs.

This leaves a discovery gap of 12 URLs.

Metric| Count
Sitemap URLs| 50
URLs discovered by standard Spider crawl| 38
URLs not discovered by standard Spider crawl| 12
Confirmed missing or broken live pages| 0

Further investigation confirmed that these 12 undiscovered URLs are live orphan blog pages.

All 12 pages were manually checked and found to be:

- Live and returning HTTP 200.
- Indexable.
- Self-referencing canonical.
- Included in the XML sitemap.
- Without incoming internal links in the All Inlinks export.

Diagnosis: 12 pages are missing from standard crawl discovery because they have no incoming internal links. They are not deleted or broken live pages.

4. Finding: 12 Orphan Blog Pages Missing from the Standard Spider Crawl

4.1 Finding Summary

The sitemap-to-crawl comparison identified 12 blog URLs that are included in the XML sitemap but were not discovered during the standard Screaming Frog Spider crawl.

Further investigation confirmed that all 12 URLs are orphan pages:

- All 12 URLs are included in the XML sitemap.
- All 12 pages return HTTP 200.
- All 12 pages are indexable.
- All 12 pages have self-referencing canonicals.
- All 12 pages have zero recorded incoming internal links.
- None of the 12 pages appears in the standard "Internal_38" crawl export.
- None has a matching Source or Destination record in either All Inlinks export ("New10Dec" and "New10Dec2").

4.2 Page-Level Evidence

#| Orphan blog page| Sitemap row| Missing_Pages row| Orphan_Audit row
1| /blog/comfortable-home-office/| 2| 2| 2
2| /blog/guide-to-sofa-fabrics/| 3| 3| 3
3| /blog/dining-table-size-guide/| 4| 4| 4
4| /blog/bookcase-styling-beginners/| 5| 5| 5
5| /blog/measure-room-before-buying/| 6| 6| 6
6| /blog/oak-furniture-care-basics/| 8| 7| 7
7| /blog/open-plan-furniture-layout/| 9| 8| 8
8| /blog/practical-entryway-storage/| 10| 9| 9
9| /blog/small-bedroom-storage-ideas/| 11| 10| 10
10| /blog/small-patio-furniture-guide/| 12| 11| 11
11| /blog/style-a-coffee-table/| 13| 12| 12
12| /blog/wood-finishes-explained/| 14| 13| 13

Crawl and inlink evidence for every listed page:

- "Internal_38": No matching URL record. The export contains 38 discovered HTML URLs in rows 2–39.
- "New10Dec": No matching URL in either Source or Destination column.
- "New10Dec2": No matching URL in either Source or Destination column.
- "Orphan_Audit": Rows 2–13 confirm HTTP 200, Indexable status, self-referencing canonicals and zero incoming links for all 12 pages.

No crawl or All Inlinks row number is assigned because these URLs have no matching records in those exports.

4.3 SEO Impact

These pages are technically accessible and indexable, but they lack internal link pathways from other pages on the website.

This creates several SEO concerns:

1. Search-engine crawlers cannot discover these pages through the site's normal internal navigation.
2. The pages receive no recorded internal link signals.
3. Their inclusion in the XML sitemap provides an additional discovery signal but does not replace internal linking.
4. Their isolation may limit the distribution of internal PageRank and contextual relevance across the website.

4.4 Recommended Action

Implement contextual internal links for all 12 orphan blog pages.

Recommended linking opportunities include:

- Relevant category pages.
- Related blog posts within the journal section.
- Relevant product pages where the content naturally supports a product recommendation.
- Appropriate homepage or navigation pathways where relevant.

After implementation, rerun the Screaming Frog Spider crawl and verify that all 12 URLs are discovered and have incoming internal links.

4.5 Conclusion

The audit confirms 12 orphan blog pages among the 50 sitemap URLs. All 12 return HTTP 200 and are indexable, but none was discovered in the standard 38-URL Spider crawl or recorded in either All Inlinks export.

This is a confirmed internal-linking and crawl-discovery issue, not a current-site HTTP error or URL mismatch.

Finding status: Confirmed — 12 orphan blog pages requiring internal-link improvements.

5. Confirmed Findings

Finding| Count| Evidence| Diagnosis
Mapped URLs matching sitemap| 50| URL_Map vs sitemap| All mapped new URLs match
URL mismatches| 0| URL_Map vs sitemap| No mismatch identified
Pages missing from standard crawl discovery| 12| Internal_38 vs sitemap| Not discovered by Spider
Orphan blog pages| 12| Orphan_Audit and All Inlinks| No incoming internal links
Confirmed missing or broken live pages| 0| Sitemap comparison and manual checks| All 12 pages are live
Current-site HTTP error pages| 0| Standard crawl and manual checks| No confirmed current-site errors

6. Legacy URL Test – Scope Limitation

The 50 legacy URL paths in the URL map are simulated paths. Because this practice project has no original legacy domain, these paths were tested against the current Vercel domain only.

The List Mode test returned:

- 50 constructed legacy URL paths tested.
- 33 URLs with HTTP 404.
- 17 URLs with HTTP 403.
- 0 redirects observed.

These results describe responses from the current Vercel host when requested with the constructed legacy paths. They do not establish whether redirects existed on an original legacy website.

Important: The 33 HTTP 404 and 17 HTTP 403 responses are excluded from confirmed migration-failure findings. No original legacy host was available to validate historical redirects.

Evidence: "Crawl_Export" tab, Address and Status Code columns.

7. Final Diagnosis and Recommendations

The audit identified one confirmed technical SEO issue: 12 orphan blog pages that were not discovered by the standard Spider crawl.

The root cause is the absence of incoming internal links.

All 50 mapped new URLs match the XML sitemap. No URL mapping mismatch or missing/broken live destination page was identified.

No current-site HTTP error pages were confirmed.

Recommended actions:

1. Add relevant internal links to the 12 orphan blog pages.
2. Link relevant articles from the journal page and related category or content pages.
3. Re-run the standard Spider crawl after implementing the internal links.
4. Confirm that all 50 sitemap URLs are discoverable through internal links.

8. Evidence Files

The supporting workbook contains:

- "URL_Map"
- "sitemap"
- "Internal_38"
- "New10Dec"
- "New10Dec2"
- "Orphan_Audit"
- "Missing_Pages"
- "Flagged_Gaps"
- "Crawl_Export"
- "Audit_Summary"

The Excel audit workbook is available in the GitHub repository.

The README provides links to both the audit workbook and this diagnosis document.
