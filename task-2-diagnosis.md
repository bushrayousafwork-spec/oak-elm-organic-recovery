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
- Screaming Frog 25.2 sitemap-based audit and All Inlinks export
- Old-to-new URL migration map
- Live page status, indexability and canonical checks

3. Executive Summary

Finding Category| Count| Status
Orphan blog pages| 12| Verified against available crawl evidence
Missing pages| Pending| Under investigation
HTTP error pages| Pending| Under investigation
URL mismatches| Pending| Under investigation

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

Count: Pending investigation.

Expected sitemap and migration-map URLs will be compared with the live crawl. Each suspected missing page will be opened and verified before classification.

6. Finding 3 – HTTP Error Pages

Count: Pending investigation.

The crawl status codes will be reviewed for 4xx and 5xx responses. Each error will be checked against the live website and supported with its URL, status code and crawl evidence.

7. Finding 4 – URL Mismatches

Count: Pending investigation.

Old URLs and their expected new destinations will be compared against actual live URLs, redirect responses and canonical targets.

8. Evidence and Deliverables

The audit evidence will include:

- Screaming Frog crawl exports.
- All Inlinks CSV export.
- Orphan audit worksheet.
- Missing-page audit worksheet.
- Error-page audit worksheet.
- URL mismatch worksheet.
- Relevant crawl screenshots and live URL verification records.

9. Audit Limitations

The 38 HTML URLs found in the standard Spider crawl and the 50 URLs listed in the XML sitemap are different discovery totals. This difference requires separate investigation and is not automatically evidence of 12 missing pages.

The earlier 443 versus 297 All Inlinks export difference is a separate internal-linking investigation and is not treated as URL migration failure.

10. Final Diagnosis

The orphan-page finding has been documented with live status, indexability, canonical and internal-link evidence. Missing pages, HTTP errors and URL mismatches will be added after individual verification.

The final diagnosis and recommended priorities will be completed once all audit categories have been checked.