oak-elm-organic-recovery

Simulated furniture store migration and organic SEO recovery practice project.

Live Website

https://oak-elm-organic-recovery.vercel.app/

Project Deliverables

- "Old vs New URL Map" (url-map.csv)
- "SEO Baseline Document" (baseline-document.md)

Project Overview

A fictional furniture e-commerce website containing 50 generated HTML pages:

- 1 homepage
- 6 category pages
- 30 product pages
- 13 blog articles

The website content and traffic figures are simulated for SEO migration and organic recovery practice.

Generation

Sample website pages and content were generated using a Python script located in "scripts/generate_site.py".

Data Disclaimer

All traffic figures are illustrative training estimates. No real GA4 or Google Search Console data was used.

Task 2 – SEO Migration Diagnosis

Audit Date: 16 December 2026

Audit Workbook

The complete Task 2 audit workbook is available here:

[Download the Task 2 SEO Migration Audit Workbook](https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery/blob/main/Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx)

The workbook includes:

- URL mapping and sitemap comparison (50 URLs).
- Standard Spider crawl results.
- Constructed legacy URL test results (33 HTTP 404, 17 HTTP 403, and 0 observed redirects on the current host).
- Orphan-page audit (12 candidates; 1 confirmed orphan).
- Missing-page checks and flagged gaps.
- Final audit summary with evidence and diagnosis.

Key Findings

- 50/50 mapped new URLs match the XML sitemap.
- 0 new URL mismatches identified.
- 1 confirmed orphan blog page identified; 12 sitemap candidates were reviewed.
- 38 URLs discovered in the standard Spider crawl.
- Constructed legacy paths returned 33 HTTP 404 and 17 HTTP 403 responses on the current Vercel host. These results do not establish the original legacy site's redirect behaviour.

Scope Limitation

This is a simulated migration exercise. No original legacy domain or client website exists. Constructed legacy URL test results are therefore reported separately and are not treated as confirmed historical migration failures.

Task 3 – Redirect and Index Coverage Audit

Audit Date: 21 December 2026

[Download the Task 3 Audit Diagnosis Workbook](https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery/blob/main/Oak_Elm_Task_3_Audit_Diagnosis.xlsx)
Key Findings

- Zero redirects observed in the 3xx Spider audit.
- Constructed legacy URL test: 31 HTTP 404 and 19 HTTP 403 responses on the current Vercel host.
- One confirmed orphan page: "/blog/oak-furniture-care-basics/".
- The other 11 sitemap candidates were not confirmed as orphans.

Scope Limitation

The project has no original legacy domain. The constructed legacy URL tests do not establish historical redirect behaviour on an original website. The 403 responses are reported separately from 404 responses.
