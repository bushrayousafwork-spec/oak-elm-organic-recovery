Oak & Elm Furniture – SEO Migration Recovery Project

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration

Live Practice Site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Task 1 – Build the Simulated Site and URL Map

Task 1 deliverables include:

- Simulated furniture website.
- Old-to-new URL mapping.
- Dated SEO baseline document.

Task 2 – Crawl and URL-Diff Diagnosis

Task 2 findings, methodology, limitations, and supporting evidence are documented in:

- Task 2 Diagnosis.
- Updated Task 2 Diagnosis.
- Task 2 Diagnosis Workbook.
[Download the Task 2 SEO Migration Audit Workbook](Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx)

Crawl Evidence Exports

- Internal HTML Crawl Export.
- 10 December All Inlinks Export.
- 10 December Re-run All Inlinks Export.

Legacy URL Test Summary

The initial test of 50 simulated legacy URL paths against the current Vercel practice host returned:

- 31 HTTP 404 responses.
- 19 HTTP 403 responses.
- 0 redirects observed.

The original legacy host does not exist. These results describe tests against the current Vercel host only and are not verified historical responses from a former domain.

Individual legacy URL paths, observed HTTP status codes, and crawl row references are documented in the Task 2 Diagnosis file under Individual Legacy URL Test Evidence.

Internal Crawl and Orphan-Page Findings

Twelve blog URLs were investigated using the sitemap and available Screaming Frog crawl exports.

Result: 12 confirmed orphan pages in the recorded crawl evidence.

All twelve pages had the following recorded metrics:

- HTTP Status: 200 OK.
- Indexability: Indexable.
- Inlinks: 0.
- Unique Inlinks: 0.
- Outlinks: 7.
- Unique Outlinks: 6.

These pages are accessible and indexable but have no recorded incoming internal links in the available crawl evidence.

The first confirmed page was:

"/blog/oak-furniture-care-basics/"

This page appears in the Internal_38 export at row 47.

The remaining eleven pages were investigated using the New10Dec2 All Inlinks export. Their individual URL records showed zero incoming internal links.

Recommended action: Add relevant contextual internal links from related blog posts and suitable category or collection pages. Keep all twelve live, indexable pages in the XML sitemap.

Task 3 – Redirect and Index Coverage Audit

[Download the Task 3 Audit Diagnosis Workbook](Oak_Elm_Task_3_Audit_Diagnosis.xlsx)

Redirect Audit – 19 December 2026

Legacy URL Indexability and HTTP Status Audit

All 50 simulated legacy URL paths were tested against the current Vercel practice host on 19 December 2026.

Audit summary:

- 31 URLs returned HTTP 404 (Not Found).
- 19 URLs returned HTTP 403 (Forbidden).
- All 50 URLs were non-indexable during this test.
- No redirects were observed.

404 – Not Found (31 URLs)

Legacy URL Path| HTTP Status| Reason
"/Blog/dining-table-size-guide.html"| 404| Not Found on current Vercel host.
"/Blog/how-to-choose-a-bed-frame.html"| 404| Not Found on current Vercel host.
"/Blog/practical-entryway-storage.html"| 404| Not Found on current Vercel host.
"/Furniture.aspx?CategoryID=1&Sort=popular"| 404| Not Found on current Vercel host.
"/Blog/open-plan-furniture-layout.html"| 404| Not Found on current Vercel host.
"/Furniture/Products/FOLDING-BALCONY-SET.HTML"| 404| Not Found on current Vercel host.
"/Furniture/Products/OPEN-OFFICE-BOOKCASE.HTML"| 404| Not Found on current Vercel host.
"/Furniture/Products/ENTRYWAY-SHOE-BENCH.HTML"| 404| Not Found on current Vercel host.
"/Furniture/Products/LOW-MEDIA-CONSOLE.HTML"| 404| Not Found on current Vercel host.
"/Furniture/Products/PINE-BEDROOM-DRESSER.HTML"| 404| Not Found on current Vercel host.
"/Furniture/Products/ROUND-BISTRO-TABLE.HTML"| 404| Not Found on current Vercel host.
"/Furniture/storage-furniture/?ref=nav"| 404| Not Found on current Vercel host.
"/Journal/COMFORTABLE-HOME-OFFICE/"| 404| Not Found on current Vercel host.
"/Journal/GUIDE-TO-SOFA-FABRICS/"| 404| Not Found on current Vercel host.
"/Journal/WOOD-FINISHES-EXPLAINED/"| 404| Not Found on current Vercel host.
"/Products/Item1043/"| 404| Not Found on current Vercel host.
"/Products/Item1048/"| 404| Not Found on current Vercel host.
"/Products/Item1053/"| 404| Not Found on current Vercel host.
"/Products/Item1058/"| 404| Not Found on current Vercel host.
"/Products/Item1063/"| 404| Not Found on current Vercel host.
"/Products/Item1068/"| 404| Not Found on current Vercel host.
"/Shop/DINING-FURNITURE/"| 404| Not Found on current Vercel host.
"/blog-post.asp?id=223"| 404| Not Found on current Vercel host.
"/blog-post.asp?id=231"| 404| Not Found on current Vercel host.
"/blog-post.asp?id=227"| 404| Not Found on current Vercel host.
"/department.asp?dept=04"| 404| Not Found on current Vercel host.
"/product-detail.asp?ID=1042&ref=category"| 404| Not Found on current Vercel host.
"/product-detail.asp?ID=1052&ref=category"| 404| Not Found on current Vercel host.
"/product-detail.asp?ID=1047&ref=category"| 404| Not Found on current Vercel host.
"/product-detail.asp?ID=1057&ref=category"| 404| Not Found on current Vercel host.
"/product-detail.asp?ID=1062&ref=category"| 404| Not Found on current Vercel host.

403 – Forbidden (19 URLs)

Legacy URL Path| HTTP Status| Reason
"/articles.php?post=221&category=home"| 403| Request denied by current host; page existence unconfirmed.
"/articles.php?post=225&category=home"| 403| Request denied by current host; page existence unconfirmed.
"/articles.php?post=229&category=home"| 403| Request denied by current host; page existence unconfirmed.
"/browse.php?section=furniture&group=6"| 403| Request denied by current host; page existence unconfirmed.
"/catalog/list.php?cat=2&view=all"| 403| Request denied by current host; page existence unconfirmed.
"/index.php?section=home&source=legacy"| 403| Request denied by current host; page existence unconfirmed.
"/product-detail.asp?ID=1067&ref=category"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1046"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1051"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1056"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1061"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1066"| 403| Request denied by current host; page existence unconfirmed.
"/product.aspx?sku=OE-1071"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1044"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1049"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1054"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1059"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1064"| 403| Request denied by current host; page existence unconfirmed.
"/shop/product.php?product_id=1069"| 403| Request denied by current host; page existence unconfirmed.

Audit limitation: These results represent responses from the current Vercel practice host, not verified historical responses from an original legacy host. The 404 responses mean the requested paths were not found on the current host. The 403 responses mean requests were denied; they do not confirm whether the underlying pages exist or are missing. Historical redirect behaviour could not be verified because the original legacy host is unavailable. These results do not establish Google de-indexing.

For the complete URL-level audit details, including indexability, canonical information, final URL, redirect hops and audit findings, see the "Legacy URL Indexability" and "Redirect_Audit" tabs in the Task 3 audit workbook.

The original legacy host is no longer available, so no historical redirect chains, loops, or homepage redirects exist to trace or verify; the 50-URL test records current-host responses only, and all proposed destinations are recommendations rather than observed redirects.

Redirect verification method: Each of the 50 legacy paths was checked individually using its HTTP response and recorded final URL and redirect-hop count. The audit recorded the requested URL, final URL and hop count for every path. No path returned an HTTP 3xx response, and all recorded hop counts were zero. Therefore, no redirect chains, loops or homepage redirects were found to report. The per-URL hop counts are documented in the "Redirect Hops" column of the "Redirect_Audit" tab in "Oak_Elm_Task_3_Audit_Diagnosis.xlsx".

Legacy URL Indexability Findings: In the separate 50-URL legacy path test, 31 URLs returned HTTP 404 and could not be found on the current host, while 19 URLs returned HTTP 403 because requests were denied by the host's Vercel mitigation layer. Both groups were non-indexable in this test. The 404 responses indicate that the requested paths were not found; the 403 responses do not confirm whether the underlying pages exist. Since the original legacy host is unavailable, these results cannot establish historical Google indexation or de-indexing.

Indexed but Orphaned Pages

The 12 orphaned blog pages identified in Task 2 are included in the 50 URLs listed in the sitemap. The index coverage check reported all 50 sitemap URLs as indexed. However, these 12 pages have zero internal inlinks and zero unique inlinks in the Screaming Frog crawl.

Therefore, these pages are reported as indexed but orphaned. Being indexed does not mean they are easily discoverable through the website's internal linking structure. They require relevant contextual internal links from suitable category pages, related blog posts, or other relevant site pages.

The index checker result is third-party checker-reported, not independently confirmed through Google Search Console.

Priority recommendation: Implement relevant permanent 301 redirects from each simulated legacy URL to its mapped destination. Investigate the Vercel mitigation response separately and ensure intended redirect rules are evaluated before any blocking response.

Google Index Coverage – 21 December 2026

All 50 URLs listed in the XML sitemap were checked using the validated Behind the Search Google Index Checker bulk tool.

- 50 URLs returned HTTP 200 in Screaming Frog's sitemap List Mode crawl.
- All 50 were classified as Indexable.
- All 50 had self-referencing canonicals.
- No Meta Robots values were detected.
- The validated checker reported all 50 URLs as indexed by Google.

The checker results are recorded as checker-reported index status. They have not been independently verified through Google Search Console because verified Search Console access was not available.

Robots.txt Review – 21 December 2026

The project's "docs/robots.txt" file was reviewed. It contains:

User-agent: *
Allow: /

Sitemap: https://oak-elm-organic-recovery.vercel.app/sitemap.xml

No "Disallow" directive was found. Therefore, no robots.txt crawl restriction is declared in this file.

Task 3 – Prioritised Fix List and Traffic Estimates

The fix list prioritises the missing legacy redirects, the Vercel-blocked legacy requests, and the twelve confirmed orphan pages.

Traffic estimates are modelled using the simulated project baseline, not actual URL-level analytics.

The baseline includes 9,000 organic sessions across 50 mapped URLs over the recorded 90-day period.

For planning purposes, an equal-share estimate is:

9,000 ÷ 50 = 180 sessions per URL.

Priority| Issue| Modelled traffic exposure| Recommended action
P1 – Critical| 31 legacy URLs return 404; no redirects| 5,580 sessions| Implement relevant permanent 301 redirects.
P1 – Critical| 19 legacy URLs return 403; no redirects| 3,420 sessions| Investigate Vercel mitigation and ensure intended redirects are processed before blocking.
P2 – High| 12 confirmed orphan blog pages| 2,160 sessions| Add relevant contextual internal links.
P3 – Medium| Post-implementation verification| Not separately estimated| Re-crawl and verify redirects, destination responses and internal links.

Traffic estimate limitation: These are planning estimates based on an equal-share assumption, not measured losses or verified traffic for individual URLs. The orphan-page estimate overlaps with the overall migration exposure and must not be added to the 9,000-session total.

Project Limitations

- This is a simulated migration recovery project.
- The original legacy domain and its historical server responses are unavailable.
- Legacy URL tests were performed against the current Vercel practice host.
- Google index status is based on a validated third-party checker, not Google Search Console verification.
- Traffic exposure figures are modelled estimates, not measured URL-level performance.
- Recommended redirects and internal-link improvements are proposed fixes, not claims of completed implementation.

Task 3 Completion Evidence

Supporting Task 3 evidence should be available in the repository, including:

- Fresh legacy URL List Mode response-code export.
- Redirect and redirect-chain reports.
- Screaming Frog sitemap List Mode crawl export.
- Index coverage workbook.
- Orphan audit evidence.
- Prioritised fix list and traffic-estimate notes.
