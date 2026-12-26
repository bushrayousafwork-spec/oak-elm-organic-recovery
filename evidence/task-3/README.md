Task 3 – SEO Migration Recovery Evidence

This folder contains the original audit exports and supporting evidence for Task 3 of the Oak & Elm Furniture simulated SEO migration recovery project.

Evidence files

- "Oak_Elm_Legacy_URL_List_Crawl_19_Dec.csv" – response-code test of 50 simulated legacy URLs.
- "Oak_Elm_Organic_Recovery_Redirection_(3xx)_Inlinks_19_Dec.csv" – Screaming Frog 3xx Inlinks export.
- "Oak_Elm_Organic_Recovery_Redirect_Chains_19_Dec.csv" – redirect-chain export.
- "Oak_Elm_Organic_Recovery_Redirect_And_Canonical_Chains_.csv" – redirect and canonical chain export.
- "Oak_Elm _Index_Coverage_Sitemap_Crawl_21_Dec.csv" – sitemap technical indexability crawl.
- "Oak_Elm_Organic_Orphan_list_m9de_export.csv" – orphan-page crawl evidence.
 "Oak_Elm_Task_3_Audit_Diagnosis.xlsx" – consolidated Task 3 audit workbook, including redirect audit, index coverage, orphan audit, priority fix list, and traffic estimates.
 
The original legacy host is no longer available, so no historical redirect chains, loops, or homepage redirects exist to trace or verify; the 50-URL test records current-host responses only, and all proposed destinations are recommendations rather than observed redirects.
1. Redirect Audit – 19 December 2026

A fresh Screaming Frog List Mode crawl tested all 50 simulated legacy URL paths against the current Vercel practice host.

Observed redirect paths

https://docs.google.com/spreadsheets/d/1kR1zKxIJuapzlKWl--cA8yB72il8Nc9LwFm-6w7_Ktw/edit?usp=sharing

The page-level audit records the requested URL, observed HTTP response, final URL, redirect hops, homepage redirect result, and proposed new destination for all 50 tested paths.

Observed path result| URLs| Redirect hops
Direct HTTP 404 – Not Found| 31| 0
Direct HTTP 403 – Forbidden| 19| 0
Total| 50| 0

All 50 requests returned their HTTP error response directly on the current host. No redirect destinations, redirect chains, loops, or homepage redirects were observed.

The exported Screaming Frog 3xx Inlinks, Redirect Chains, and Redirect & Canonical Chains reports contained no records. This is consistent with the zero-redirect finding.

HTTP header verification – 21 December 2026

A sample of legacy URLs was manually checked using "curl.exe -I".

- "/index.php?section=home&source=legacy" returned HTTP 403 Forbidden with "Server: Vercel" and "X-Vercel-Mitigated: deny". This confirms that Vercel mitigation denied the request; it does not establish that the requested page exists.
- "/product.aspx?sku=OE-1061" and "/Products/Item1063/" returned HTTP 404 Not Found with "X-Vercel-Error: NOT_FOUND".
- The mapped current destination "/products/three-seat-fabric-sofa/" returned HTTP 200 OK.

Required redirect mapping and fixes

The original legacy host does not exist, so historical redirect behaviour cannot be verified. The observed error responses must not be represented as historical redirect results.

The old-to-new URL map provides the intended destination for each legacy path. The proposed recovery action is to implement a relevant permanent 301 redirect from each old path to its mapped new destination. These are proposed fixes, not redirects observed during the audit.

The 19 URLs returning 403 require investigation of the current host's access restrictions and redirect handling. They must not automatically be treated as confirmed missing pages.

Redirect verification method: Each of the 50 legacy paths was checked individually using its HTTP response and recorded final URL and redirect-hop count. The audit recorded the requested URL, final URL and hop count for every path. No path returned an HTTP 3xx response, and all recorded hop counts were zero. Therefore, no redirect chains, loops or homepage redirects were found to report. The per-URL hop counts are documented in the "Redirect Hops" column of the "Redirect_Audit" tab in "Oak_Elm_Task_3_Audit_Diagnosis.xlsx".

2. Index Coverage and Legacy URL Findings

The 50 simulated legacy URLs were also assessed for their current-host response and crawl indexability.

https://docs.google.com/spreadsheets/d/1kR1zKxIJuapzlKWl--cA8yB72il8Nc9LwFm-6w7_Ktw/edit?usp=sharing

Observed result| Count| Crawl indexability| Reason
HTTP 404| 31| Non-Indexable| Current host returned Not Found for the requested legacy path.
HTTP 403| 19| Non-Indexable| Current host returned Forbidden. The underlying page existence cannot be confirmed from this response.

The individual URLs, status codes, indexability classifications, and audit findings are recorded in the Task 3 audit workbook.

Legacy URL Indexability Findings: In the separate 50-URL legacy path test, 31 URLs returned HTTP 404 and could not be found on the current host, while 19 URLs returned HTTP 403 because requests were denied by the host's Vercel mitigation layer. Both groups were non-indexable in this test. The 404 responses indicate that the requested paths were not found; the 403 responses do not confirm whether the underlying pages exist. Since the original legacy host is unavailable, these results cannot establish historical Google indexation or de-indexing.

Indexed but Orphaned Pages

The 12 orphaned blog pages identified in Task 2 are included in the 50 URLs listed in the sitemap. The index coverage check reported all 50 sitemap URLs as indexed. However, these 12 pages have zero internal inlinks and zero unique inlinks in the Screaming Frog crawl.

Therefore, these pages are reported as indexed but orphaned. Being indexed does not mean they are easily discoverable through the website's internal linking structure. They require relevant contextual internal links from suitable category pages, related blog posts, or other relevant site pages.

The index checker result is third-party checker-reported, not independently confirmed through Google Search Console.

These 50 legacy-path results are current-host crawl findings. They are not proof that Google has de-indexed 50 pages.

Current sitemap coverage – 21 December 2026

The sitemap List Mode crawl recorded:

- 50 sitemap URLs tested.
- 50 URLs returned HTTP 200.
- 50 URLs were classified as Indexable.
- All 50 had self-referencing canonicals.
- No Meta Robots values were detected.

The external index checker reported all 50 sitemap URLs as indexed. This is checker-reported status and has not been independently confirmed through Google Search Console.

Robots.txt review

The project's "docs/robots.txt" file was reviewed. It contains:

User-agent: *
Allow: /

Sitemap: https://oak-elm-organic-recovery.vercel.app/sitemap.xml

No "Disallow" directive was found. Therefore, no robots.txt crawl restriction is declared in this file.

3. Prioritised Fix List and Modelled Traffic Exposure

The traffic figures use an equal-share planning assumption of 180 sessions per URL, calculated from 9,000 organic sessions across 50 URLs during the 90-day baseline.

These are modelled exposure estimates, not measured URL-level traffic or confirmed traffic losses.

https://docs.google.com/spreadsheets/d/1kR1zKxIJuapzlKWl--cA8yB72il8Nc9LwFm-6w7_Ktw/edit?usp=sharing

Priority| Fix item| Estimated traffic exposure| Rank reason
P1 – Critical| Resolve the 31 legacy paths returning 404 by implementing relevant 301 redirects to mapped destinations.| 5,580 sessions| These paths currently fail to reach their intended new destinations.
P1 – Critical| Investigate the 19 legacy paths returning 403 and ensure intended redirects can operate correctly.| 3,420 sessions| Access-denied responses prevent confirmation and successful reachability of intended destinations.
P2 – High| Add relevant contextual internal links to the 12 confirmed orphan blog pages.| 2,160 sessions| All 12 pages have zero Inlinks and zero Unique Inlinks in the recorded crawl.
P3 – Medium| Re-crawl and verify the implemented redirects and internal links after fixes.| Not separately estimated| Verification is required to confirm successful recovery and identify remaining issues.

Traffic estimation note

The calculation is:

"9,000 organic sessions ÷ 50 URLs = 180 estimated sessions per URL"

The estimates may overlap and must not be added together as total lost traffic. They are planning estimates only, not measured URL-level performance.

4. Project Scope and Limitations

This is a simulated migration exercise. The original legacy host/domain does not exist. Therefore, the 404 and 403 responses represent tests against the current Vercel practice host only, not verified historical responses from a former website.

The redirect destinations listed in the audit workbook are proposed mappings from the URL map. They are not live redirects observed during the audit.
