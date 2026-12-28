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
## Task 4 — Deployment, Redirect Verification & Handover

### 1. Deployment

- Deployed the Task 4 fix batch to the Vercel Preview environment.
- Preview URL: https://oak-elm-organic-recovery-git-task-4-deployment-bushrayousafwork.vercel.app/
- Production `main` branch was not modified.
- Added `vercel.json` with 50 migration redirect rules generated from `url-map.csv`.
- Redirect rules use temporary redirects (307) during the Preview validation phase.

### 2. Indexability and Internal Linking

- Updated the site generator to include `index,follow` on all 50 HTML pages.
- Confirmed the generated sitemap contains 50 URLs.
- Updated `robots.txt` to allow crawling.
- Added a contextual internal link to `/blog/oak-furniture-care-basics/` to address the previously identified orphan page.
- The orphan page remains a live page and is not redirected.

### 3. Decision on the 19 Previously Mitigated URLs

Task 3 recorded 19 URLs as `403 Forbidden` on the simulated Vercel host. These responses were associated with host-level deployment protection and did not prove that the destination content was missing.

The Task 4 decision was to redirect each URL to its relevant mapped destination because all 19 mapped destination pages exist in the generated site.

### 4. Redirect Verification Results

| Verification | Result |
|---|---:|
| Total mitigated URLs tested | 19 |
| Redirect responses | 19 × 307 |
| Correct mapped destinations | 19/19 |
| Destination page responses | 19 × 200 |
| Failed checks | 0 |
| Redirect hops | 1 per URL |

Verification was performed using a Python HTTP script against the publicly accessible Preview deployment. The script checked the initial redirect response and then the destination page response.

### 5. Evidence Files

- `evidence/task-4/Task_4_19_Mitigated_URL_Decision_Log.csv`
- `evidence/task-4/Task_4_19_Redirect_Verification.csv`
- `scripts/verify_task4_redirects.py`

### 6. Deployment and Audit Limitations

- The original legacy website/domain was unavailable. Therefore, this verification confirms the configured migration rules on the simulated Preview deployment, not historical redirects from the original host.
- Screaming Frog's automated crawl was restricted by Vercel Deployment Protection. Python HTTP verification was used as an alternative for the 19 previously mitigated URLs.
- The 307 redirects are temporary. A permanent redirect policy should be considered before Production release.
- Production promotion and final production validation remain pending.
-
