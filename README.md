Oak & Elm Furniture – SEO Migration Recovery Project

Project: Organic Recovery Plan for a Simulated Furniture Store After a Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

This repository documents a simulated furniture-store migration recovery exercise. All traffic figures are illustrative planning estimates, not measured URL-level performance.

Task 1 – Build the simulated site and URL map

Task 1 deliverables include the simulated furniture website, old-to-new URL map, and dated SEO baseline.

Task 2 – Crawl and URL-diff diagnosis

Task 2 findings, methodology, and supporting evidence are documented in:

Task 2 Diagnosis
Task 2 SEO Migration Diagnosis Workbook
Task 2 findings

The sitemap contains 50 URLs, while the Screaming Frog Internal HTML crawl contained 38 URLs.

Twelve sitemap blog pages were confirmed as orphaned in the recorded crawl checks: each had HTTP 200, was indexable, and had zero Inlinks and zero Unique Inlinks.
The 12 orphaned pages are indexed according to the external index checker, but their lack of internal inlinks reduces discoverability through the site's internal linking structure.

Task 3 – SEO Migration Recovery Evidence

This section contains the original audit exports and supporting evidence for Task 3.

Evidence files

Oak_Elm_Legacy_URL_List_Crawl_19_Dec.csv – response-code test of 50 simulated legacy URLs.
Oak_Elm_Organic_Recovery_Redirection_(3xx)_Inlinks_19_Dec.csv – Screaming Frog 3xx Inlinks export.
Oak_Elm_Organic_Recovery_Redirect_Chains_19_Dec.csv – redirect-chain export.
Oak_Elm_Organic_Recovery_Redirect_And_Canonical_Chains_.csv – redirect and canonical chain export.
Oak_Elm _Index_Coverage_Sitemap_Crawl_21_Dec.csv – sitemap technical indexability crawl.
Oak_Elm_Organic_Orphan_list_m9de_export.csv – orphan-page crawl evidence.
Oak_Elm_Task_3_Audit_Diagnosis.xlsx – consolidated Task 3 audit workbook, including redirect audit, index coverage, orphan audit, priority fix list, and traffic estimates.

The original legacy host/domain is unavailable because this is a simulated migration exercise. The 50-URL test records current-host responses only. Proposed destinations are recommendations from the old-to-new URL map, not observed redirects.

1. Redirect Audit – 19 December 2026
2. A fresh Screaming Frog List Mode crawl tested all 50 simulated legacy URL paths against the current Vercel practice host.
Page-level audit: Redirect Audit Google Sheet

The page-level audit records the requested URL, observed HTTP response, final URL, redirect hops, homepage redirect result, and proposed new destination for all 50 tested paths. The complete row-level details are also retained in the Redirect_Audit tab of the Task 3 workbook.

Redirect test summary

Observed result on current Vercel host

URLs
Redirect hops
Direct HTTP 404 – Not Found
31
0
Direct HTTP 403 – Forbidden
19
0
Total
50
0

All 50 requests returned their HTTP error response directly on the current host. No redirect destinations, redirect chains, loops, or homepage redirects were observed.

Category URLs Finding
Confirmed Not Found 31 HTTP 404
Blocked by Host Mitigation 19 HTTP 403; X-Vercel-Mitigated: deny

The 19 URLs returning HTTP 403 are classified as blocked by Vercel host mitigation, not as missing pages. Their existence cannot be confirmed from these responses. Only the 31 URLs returning HTTP 404 are classified as confirmed Not Found.
The exported Screaming Frog 3xx Inlinks, Redirect Chains, and Redirect & Canonical Chains reports contained no records. This is consistent with the zero-redirect finding.

HTTP header verification – 21 December 2026
A sample of legacy URLs was manually checked using curl.exe -I:
/index.php?section=home&source=legacy returned HTTP 403 Forbidden with Server: Vercel and X-Vercel-Mitigated: deny. This confirms that Vercel mitigation denied the request; it does not establish that the requested page exists.
/product.aspx?sku=OE-1061 and /Products/Item1063/ returned HTTP 404 Not Found with X-Vercel-Error: NOT_FOUND.
The mapped current destination /products/three-seat-fabric-sofa/ returned HTTP 200 OK.
Required redirect mapping and proposed fixes
The original legacy host is unavailable, so historical redirect behaviour cannot be verified. The observed error responses must not be represented as historical redirect results.
The old-to-new URL map in url-map.csv provides the intended destination for each legacy path. The proposed recovery action is to implement a relevant permanent 301 redirect from each old path to its mapped new destination. These are proposed fixes, not redirects observed during the audit.
The 19 URLs returning 403 require investigation of the current host's access restrictions and redirect handling. A 403 response does not confirm that the underlying page is missing; these URLs must not automatically be treated as confirmed 404s.
Redirect verification method: Each of the 50 legacy paths was checked individually using its HTTP response and recorded final URL and redirect-hop count. No path returned an HTTP 3xx response, and all recorded hop counts were zero. Therefore, no redirect chains, loops, or homepage redirects were found in this current-host test. Per-URL hop counts are documented in the Redirect Hops column of the Redirect_Audit tab in Oak_Elm_Task_3_Audit_Diagnosis.xlsx.

3. Legacy URL Indexability and HTTP Status Audit

All 50 simulated legacy URL paths were tested against the current Vercel practice host on 19 December 2026.
Audit summary:
31 URLs returned HTTP 404 (Not Found).
19 URLs returned HTTP 403 (Forbidden).
All 50 tested paths were classified as non-indexable in this test.
No redirects were observed.
404 – Not Found (31 URLs)
Legacy URL path
HTTP status
Reason
/Blog/dining-table-size-guide.html
404
Not Found on current Vercel host.
/Blog/how-to-choose-a-bed-frame.html
404
Not Found on current Vercel host.
/Blog/practical-entryway-storage.html
404
Not Found on current Vercel host.
/Furniture.aspx?CategoryID=1&Sort=popular
404
Not Found on current Vercel host.
/Blog/open-plan-furniture-layout.html
404
Not Found on current Vercel host.
/Furniture/Products/FOLDING-BALCONY-SET.HTML
404
Not Found on current Vercel host.
/Furniture/Products/OPEN-OFFICE-BOOKCASE.HTML
404
Not Found on current Vercel host.
/Furniture/Products/ENTRYWAY-SHOE-BENCH.HTML
404
Not Found on current Vercel host.
/Furniture/Products/LOW-MEDIA-CONSOLE.HTML
404
Not Found on current Vercel host.
/Furniture/Products/PINE-BEDROOM-DRESSER.HTML
404
Not Found on current Vercel host.
/Furniture/Products/ROUND-BISTRO-TABLE.HTML
404
Not Found on current Vercel host.
/Furniture/storage-furniture/?ref=nav
404
Not Found on current Vercel host.
/Journal/COMFORTABLE-HOME-OFFICE/
404
Not Found on current Vercel host.
/Journal/GUIDE-TO-SOFA-FABRICS/
404
Not Found on current Vercel host.
/Journal/WOOD-FINISHES-EXPLAINED/
404
Not Found on current Vercel host.
/Products/Item1043/
404
Not Found on current Vercel host.
/Products/Item1048/
404
Not Found on current Vercel host.
/Products/Item1053/
404
Not Found on current Vercel host.
/Products/Item1058/
404
Not Found on current Vercel host.
/Products/Item1063/
404
Not Found on current Vercel host.
/Products/Item1068/
404
Not Found on current Vercel host.
/Shop/DINING-FURNITURE/
404
Not Found on current Vercel host.
/blog-post.asp?id=223
404
Not Found on current Vercel host.
/blog-post.asp?id=231
404
Not Found on current Vercel host.
/blog-post.asp?id=227
404
Not Found on current Vercel host.
/department.asp?dept=04
404
Not Found on current Vercel host.
/product-detail.asp?ID=1042&ref=category
404
Not Found on current Vercel host.
/product-detail.asp?ID=1052&ref=category
404
Not Found on current Vercel host.
/product-detail.asp?ID=1047&ref=category
404
Not Found on current Vercel host.
/product-detail.asp?ID=1057&ref=category
404
Not Found on current Vercel host.
/product-detail.asp?ID=1062&ref=category
404
Not Found on current Vercel host.
403 – Forbidden (19 URLs)
Legacy URL path
HTTP status
Reason
/articles.php?post=221&category=home
403
Request denied by current host; page existence unconfirmed.
/articles.php?post=225&category=home
403
Request denied by current host; page existence unconfirmed.
/articles.php?post=229&category=home
403
Request denied by current host; page existence unconfirmed.
/browse.php?section=furniture&group=6
403
Request denied by current host; page existence unconfirmed.
/catalog/list.php?cat=2&view=all
403
Request denied by current host; page existence unconfirmed.
/index.php?section=home&source=legacy
403
Request denied by current host; page existence unconfirmed.
/product-detail.asp?ID=1067&ref=category
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1046
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1051
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1056
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1061
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1066
403
Request denied by current host; page existence unconfirmed.
/product.aspx?sku=OE-1071
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1044
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1049
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1054
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1059
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1064
403
Request denied by current host; page existence unconfirmed.
/shop/product.php?product_id=1069
403

Category URLs Finding
Confirmed Not Found 31 HTTP 404
Blocked by Host Mitigation 19 HTTP 403; X-Vercel-Mitigated: deny

The 19 URLs returning HTTP 403 are classified as blocked by Vercel host mitigation, not as missing pages. Their existence cannot be confirmed from these responses. Only the 31 URLs returning HTTP 404 are classified as confirmed Not Found.

Request denied by current host; page existence unconfirmed.

Audit limitation: These results represent responses from the current Vercel practice host, not verified historical responses from an original legacy host. The 404 responses mean the requested paths were not found on the current host. The 403 responses mean requests were denied; they do not confirm whether the underlying pages exist or are missing. Historical redirect behaviour could not be verified because the original legacy host is unavailable. These results do not establish Google de-indexing.
For complete URL-level details, including indexability, canonical information, final URL, redirect hops, and audit findings, see the Legacy URL Indexability and Redirect_Audit tabs in Oak_Elm_Task_3_Audit_Diagnosis.xlsx.

Current sitemap coverage – 21 December 2026
The sitemap List Mode crawl recorded:
50 sitemap URLs tested.
50 URLs returned HTTP 200.
50 URLs were classified as indexable.
All 50 had self-referencing canonicals.
No Meta Robots values were detected.
The external index checker reported all 50 sitemap URLs as indexed. This is third-party checker-reported status and has not been independently confirmed through Google Search Console.
Indexed but orphaned pages
The 12 orphaned blog pages identified in Task 2 are included in the 50 URLs listed in the sitemap. The index coverage check reported all 50 sitemap URLs as indexed. However, these 12 pages have zero internal Inlinks and zero Unique Inlinks in the recorded Screaming Frog crawl.
Therefore, these pages are reported as indexed but orphaned. Being indexed does not mean they are easily discoverable through the website's internal linking structure. They require relevant contextual internal links from suitable category pages, related blog posts, or other relevant site pages.
The index checker result is third-party checker-reported, not independently confirmed through Google Search Console.
Robots.txt review
The project's docs/robots.txt file was reviewed. It contains:
User-agent: *
Allow: /

Sitemap: https://oak-elm-organic-recovery.vercel.app/sitemap.xml
No Disallow directive was found. Therefore, no robots.txt crawl restriction is declared in this file.
4. Prioritised Fix List and Modelled Traffic Exposure
The traffic figures use an equal-share planning assumption of 180 sessions per URL, calculated from 9,000 organic sessions across 50 URLs during the 90-day baseline.
These are modelled exposure estimates, not measured URL-level performance or confirmed traffic losses.
Priority
Fix item
Estimated traffic exposure
Rank reason
P1 – Critical
Resolve the 31 legacy paths returning 404 by implementing relevant permanent 301 redirects using the old-to-new URL mappings in url-map.csv.
5,580 sessions
These paths currently return confirmed Not Found responses on the current test host and need relevant destination mapping.
P1 – Critical
Investigate the 19 legacy paths returning 403 and ensure intended redirect rules can operate correctly after access restrictions are understood.
3,420 sessions
A 403 response does not confirm that the page is gone. The 3,420 sessions represent modelled exposure, not confirmed traffic loss; investigate Vercel mitigation before deciding the correct redirect behaviour.
P2 – High
Add relevant contextual internal links to the 12 confirmed orphan blog pages.
2,160 sessions
All 12 pages have zero Inlinks and zero Unique Inlinks in the recorded crawl, reducing internal discoverability.
P3 – Medium verification plan (not yet performed): After the recommended fixes are implemented in the next task, re-crawl the 50 legacy paths in Screaming Frog List Mode. Verify that intended 301 redirects reach the mapped destinations, final destinations return HTTP 200, and no chains, loops, or homepage redirects occur. Re-crawl the 12 orphan pages and confirm that each has relevant internal inlinks. Record the results. This is a planned validation activity; these checks have not yet been completed and no separate traffic estimate is assigned.
Traffic estimation note
The calculation is:
9,000 organic sessions ÷ 50 URLs = 180 estimated sessions per URL
The estimates may overlap and must not be added together as total lost traffic. They are planning estimates only, not measured URL-level performance.
5. Project Scope and Limitations
This is a simulated migration exercise. The original legacy host/domain does not exist. Therefore, the 404 and 403 responses represent tests against the current Vercel practice host only, not verified historical responses from a former website.
The redirect destinations listed in the audit workbook are proposed mappings from url-map.csv. They are not live redirects observed during the audit. The 403 responses indicate denied requests and do not prove that the underlying pages are missing. The external index checker results are not a substitute for Google Search Console confirmation.

Task 4 — Final Deployment, Verification & Decision Log

1. Deployment

- Merged into the public "main" branch.
- Merge commit: "f1d115a"
- Vercel Production deployment: Ready.
- Live site: https://oak-elm-organic-recovery.vercel.app/

2. Redirect Verification

All 50 mapped URLs passed automated verification:

- 50/50 sources returned the expected temporary 307 redirect.
- 50/50 mapped destinations returned HTTP 200.
- 50 PASS, 0 CHECK.
- No additional destination hop was detected.

3. Priority Decisions

The Task 3 audit identified:

- P1: 31 URLs returned 404 on the simulated Vercel host. These were prioritised for mapped redirects.
- P2: 19 URLs returned 403 due to Vercel host mitigation. These were not treated as confirmed missing pages.

All 50 URLs were included in the deployment batch. Each URL has an equal-share planning estimate of 180 organic sessions (9,000 baseline organic sessions / 50 URLs). This is not measured URL-level traffic.

4. Indexability and Internal Linking

- Added "index,follow" to all 50 generated HTML pages.
- Confirmed 50 sitemap URLs.
- Confirmed "robots.txt" allows crawling.
- Added an internal link to the previously confirmed orphan blog page.

5. Trade-off

Used temporary 307 redirects instead of permanent 301/308 redirects. This preserves flexibility for validation and rollback, but permanent redirect signals are deferred until the mappings receive final approval.

6. Second Batch

- Review permanent redirect implementation.
- Investigate the 19 host-mitigated URLs.
- Validate historical behaviour if the original legacy domain becomes available.
- Compare URL-level performance with Google Search Console data when available.
- Complete an independent Screaming Frog re-crawl.

7. Evidence

- "evidence/task-4/Task_4_All_50_Redirect_Audit.csv"
- "evidence/task-4/Task_4_Final_50_URL_Decision_Log.csv"
- evidence/task-4/Task_4_19_Mitigated_URL_Decision_Log.csv
- evidence/task-4/Task_4_19_Redirect_Verification.csv
- "scripts/verify_all_task4_redirects.py"
- "vercel.json"

8. Repeatable Verification

Run from the project root:

1. "python scripts/generate_site.py"
2. "python scripts/generate_vercel_redirects.py"
3. "python -m json.tool vercel.json"
4. Deploy through Vercel.
5. "python scripts/verify_all_task4_redirects.py"

Scope note: This is a simulated migration project. The original legacy domain is unavailable, so the results verify the current Vercel deployment, not historical redirects on the original domain.

Task 5 – Review of 19 Host-Mitigated Legacy URLs

1. Objective

Reviewed all 19 legacy URLs that returned HTTP 403 during the Task 3 audit. The purpose was to decide whether each URL should redirect to its mapped replacement or remain blocked.

2. Evidence and Validation

- Matched all 19 legacy URLs against "url-map.csv" (19/19 exact matches).
- Confirmed all 19 mapped destination HTML files exist.
- Confirmed destination page types: 13 products, 3 blogs, 2 categories and 1 homepage.
- Created an individual decision reason for every URL in the Task 5 decision log.

3. Decisions

- Redirect: 19 URLs.
- Stay blocked: 0 URLs.
- Each URL is assigned to its mapped destination because the replacement is available and the mapping is recorded in the migration URL map.
- The Task 3 HTTP 403 responses were attributed to host mitigation, not confirmed missing source pages.

4. Evidence Limitation

The original legacy domain and historical source content are unavailable. Therefore, historical content equivalence and original server behaviour could not be independently verified. The 403 response must not be interpreted as proof that a legacy page was missing.

5. Evidence File

- "evidence/task-5/Task_5_19_Mitigated_URL_Decision_Log.csv"

These are documented migration decisions. They do not represent a new redirect deployment or independent live verification of the 19 legacy URLs.



## Task 5 - Second Deployment and Crawl Validation

### 1. Objective

Deploy a crawlable Journal hub and validate the internal linking and on-page recovery work through a fresh Screaming Frog Spider crawl of the live Vercel practice site.

### 2. Deployment Changes

- Added a crawlable Journal hub at `/blog/`.
- Added links to all 13 blog articles from the hub.
- Updated the global Journal navigation and homepage Journal link to point to `/blog/`.
- Added the hub URL to the XML sitemap, increasing the sitemap from 50 to 51 URLs.
- The legacy URL map remains at 50 mappings; the new hub is not a legacy URL mapping.

### 3. Live Crawl Results

A Screaming Frog Spider crawl of the live Vercel practice site was recorded on 30 December 2026 at approximately 01:59 UTC.

- Internal HTML URLs discovered: 51, compared with 38 in the earlier recorded crawl.
- HTTP 200 responses: 51/51.
- Indexable HTML URLs: 51/51.
- Meta robots `index,follow`: 51/51.
- URLs with zero inlinks: 0.
- Missing titles: 0.
- Missing meta descriptions: 0.
- Missing H1 headings: 0.
- Duplicate titles: 0.
- Duplicate meta descriptions: 0.
- Crawl depth: 1 URL at depth 0, 7 at depth 1 and 43 at depth 2.
- All Inlinks records: 426, compared with 297 in the baseline.
Hyperlink records: 375, compared with 259.
HTML canonical records: 51, compared with 38.
Zero pages with zero inlinks.
Zero missing titles, meta descriptions and H1 headings.
12 previously orphaned articles were linked through the Journal hub.



The 12 blog articles previously identified as orphan pages now have internal inbound links in the live crawl. The All Inlinks export contains 26 inbound hyperlink records to these 12 destinations; all 26 records returned HTTP 200 and were marked crawlable and follow.

### 4. Before-and-After Comparison

The primary link comparison uses the 10 December 2026 Screaming Frog 25.2 All Inlinks export (297 records) and the 30 December 2026 live-site crawl (426 records). Both crawls were performed in Spider mode. The 30 December software version could not be independently verified from the retained export evidence, so exact version equivalence is not claimed.

| Metric | 10 December 2026 | 30 December 2026 | Change |
|---|---:|---:|---|
| Internal HTML URLs | 38 | 51 | +13 |
| All Inlinks records | 297 | 426 | +129 |
| Unique source URLs | 38 | 51 | +13 |
| Unique destination URLs | 38 | 51 | +13 |
| All Inlinks records returning HTTP 200 | 297 | 426 | +129 |
| HTML Canonical records | 38 | 51 | +13 |
| Hyperlink records | 259 | 375 | +116 |
| Indexable HTML URLs | 38/38 | 51/51 | 13 more URLs; 100% both |
| HTTP 200 HTML URLs | 38/38 | 51/51 | 13 more URLs; 100% both |
| Missing titles | 0 | 0 | No change |
| Missing meta descriptions | 0 | 0 | No change |
| Missing H1 headings | 0 | 0 | No change |
| Explicit index, follow Meta Robots | 0/38 explicit directives; pages were indexable by default (no evidence of noindex) | 51/51 pages explicity set to index, follow | Explicit directive added to all 51 pages; baseline pages were not treated as blocked |
Previously migrated URLs | 19 returned HTTP 403 (host mitigation)  | 19 returned HTTP; all mapped destinations returned HTTP 200 | 19 redirected and destination-verified
| Crawl mode | Spider | Spider | Same mode |
| Screaming Frog version | 25.2 | Not independently verified | Equivalence unconfirmed |
| JavaScript rendering settings | Historical setting not retained | Historical equivalence cannot be verified | Cannot confirm |
| Include/Exclude filters | Historical settings not retained | Historical equivalence cannot be verified | Cannot confirm |
| Actual GA4/GSC traffic comparison | Not available | Not available | Not measured |

Journal hub impact: The new crawlable "/blog/" hub linked to all 13 blog articles, improving their internal discovery and contributing to the increase from 297 to 426 All Inlinks records. The 129-record increase includes 116 additional Hyperlink records and 13 additional HTML Canonical records.

Historical context: The 7 December 2026 Screaming Frog v24.2 export contained 443 All Inlinks records. It is included as historical context only, not as the primary comparison, because the 10 December v25.2 export is the closest pre-change crawl. The version difference is a known caveat.

The 12 orphan blog pages were individually confirmed in the Task 2 diagnosis. They were not represented in the 10 December 38-row Internal export, so its zero-inlink count does not prove that no orphan pages existed. In the 30 December crawl, all 12 previously confirmed orphan blog destinations had incoming internal hyperlinks. The All Inlinks export records 26 inbound hyperlink records to these 12 destinations; all 26 returned HTTP 200 and were marked crawlable and follow.

The All Inlinks record count increased by 129: 116 additional Hyperlink records and 13 additional HTML Canonical records. The Journal hub was added as a new crawlable HTML page and linked to all 13 blog articles. This improved discovery and internal linking, including links to the 12 previously confirmed orphan articles. The current crawl discovered 13 more HTML URLs. These observed differences should not be interpreted as proof that 116 links were independently added without any change in crawl scope.



**Historical context:** The 7 December 2026 Screaming Frog v24.2 export contained 443 All Inlinks records. It is not used as the primary comparison because the 10 December v25.2 export is the closest pre-change crawl. The version difference is a known caveat.

Blank Meta Robots fields in the earlier export do not mean noindex. The comparison records the addition of explicit index,follow directives on all current HTML pages. Titles, descriptions and H1 headings were complete in both Internal exports.



**Items that did not change:** Missing titles, meta descriptions and H1 headings remained at zero because these issues were not present in either measured Internal export. Actual organic traffic and Google indexing status were not re-measured because real GA4/GSC data was unavailable; these are unmeasured, not unchanged results. The original legacy host also remains unavailable, so its historical redirect behaviour could not be re-tested. On the current Vercel practice host, the 19 mapped patterns were verified as HTTP 307 with final destinations returning HTTP 200.

### 5. Evidence Files

- `oak-elm-organic-internal_all.csv` - earlier 38-row Internal export, retained as supporting context.
- `oak-elm-organic-recovery-10-Dec-2-all_inlinks.csv` - 10 December Screaming Frog 25.2 All Inlinks export (297 records).
- `evidence/task-5/Task_5_After_Journal_Hub_Internal_HTML.csv` - 30 December Internal HTML export (51 rows).
- `evidence/task-5/Task_5_After_Journal_Hub_All_Inlinks.csv` - 30 December All Inlinks export (426 records).
- `evidence/task-5/Task_5_19_Mitigated_URL_Decision_Log.csv` - URL-by-URL decision record.

These are documented migration decisions, not a separate redirect deployment. The 19 URL patterns were subsequently reverified against the live Vercel practice domain on 2 January 2027, as documented in the latest redirect verification evidence. This does not establish historical redirect behaviour on the unavailable original legacy domain.

### 6. Methodology and Limitations

The 10 December baseline All Inlinks export was generated using Screaming Frog 25.2 and contains 297 records. The 30 December crawl was performed in Screaming Frog Spider mode against the live Vercel practice site. The original crawler configuration file and complete settings for both dates were not available, so identical settings cannot be independently established. Both runs are identified as Spider mode, but historical JavaScript rendering and Include/Exclude filter settings could not be recovered. Therefore, the comparison is transparent and descriptive, not a claim that every crawl setting was identical. The 10 December Internal export contains 38 rows and is supporting context; the 25.2 All Inlinks export is used for the link-record comparison.

The 12 orphan pages are compared using the individual Task 2 orphan audit and the 30 December crawl evidence, not by treating the 10 December 38-row Internal export as a complete representation of all 50 sitemap pages.

The simulated traffic baseline (1 September to 29 November 2026) remains illustrative training data: 9,000 organic sessions, 168,000 impressions, 8,400 clicks, 5.0% CTR and average position 18.0. No actual GA4 or Google Search Console data was available, so no measured traffic recovery or ranking improvement is claimed.

These results demonstrate live-site crawl discovery, HTTP responses, indexability directives and internal-link improvements. They do not prove that Google has indexed the pages or that organic traffic has increased. Google Search Console confirmation and historical legacy-domain redirect behaviour remain outside the available evidence.


### Task 5 Redirect Verification

On 30 December 2026, all 19 remaining mapped URL patterns returned HTTP 307. Each Location header pointed to its mapped destination path. A separate follow-up test confirmed all 19 final destination URLs returned HTTP 200. The test was performed on the current Vercel practice host because the original legacy host was unavailable; it does not establish historical redirect behaviour on the original host. Evidence: `evidence/task-5/Task_5_Redirect_Verification_30_Dec_2026.txt`.
