Task 2 – SEO Migration Diagnosis

Project: Oak & Elm Furniture – Organic Recovery Plan After a Website Migration

Live practice site: https://oak-elm-organic-recovery.vercel.app/

Repository: https://github.com/bushrayousafwork-spec/oak-elm-organic-recovery

Diagnosis update: 17 December 2026

1. Scope and method

This is a simulated furniture-store migration exercise. The original legacy host/domain does not exist. The legacy URLs in the URL map are simulated paths, so requests made to those paths on the current Vercel host cannot establish the historical HTTP status or redirect behaviour of a former website.

The diagnosis uses the supplied Screaming Frog workbook exports and the user's browser checks. The supporting workbook is 
[Updated Task 2 Diagnosis Workbook](Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx)

2. Legacy-path test results
3. Individual Legacy URL Test Evidence

The following 50 simulated legacy paths were tested against the current Vercel host. Row numbers refer to the Crawl_Export sheet, assuming the header is in row 1.

Crawl row| Tested URL path| Observed status
2| "/Blog/practical-entryway-storage.html"| 404
3| "/Blog/dining-table-size-guide.html"| 404
4| "/Furniture.aspx?CategoryID=1&Sort=popular"| 404
5| "/Blog/open-plan-furniture-layout.html"| 404
6| "/Blog/how-to-choose-a-bed-frame.html"| 404
7| "/Furniture/Products/ENTRYWAY-SHOE-BENCH.HTML"| 404
8| "/Furniture/Products/LOW-MEDIA-CONSOLE.HTML"| 404
9| "/Furniture/Products/OPEN-OFFICE-BOOKCASE.HTML"| 404
10| "/Furniture/Products/PINE-BEDROOM-DRESSER.HTML"| 404
11| "/Furniture/Products/ROUND-BISTRO-TABLE.HTML"| 404
12| "/Furniture/Products/FOLDING-BALCONY-SET.HTML"| 404
13| "/Furniture/storage-furniture/?ref=nav"| 404
14| "/Journal/COMFORTABLE-HOME-OFFICE/"| 404
15| "/Journal/GUIDE-TO-SOFA-FABRICS/"| 404
16| "/Journal/WOOD-FINISHES-EXPLAINED/"| 404
17| "/Products/Item1043/"| 404
18| "/Products/Item1048/"| 404
19| "/Products/Item1053/"| 404
20| "/Products/Item1058/"| 404
21| "/Products/Item1063/"| 404
22| "/Products/Item1068/"| 404
23| "/Shop/DINING-FURNITURE/"| 404
24| "/articles.php?post=225&category=home"| 403
25| "/articles.php?post=221&category=home"| 403
26| "/articles.php?post=229&category=home"| 403
27| "/blog-post.asp?id=223"| 404
28| "/blog-post.asp?id=227"| 404
29| "/blog-post.asp?id=231"| 404
30| "/browse.php?section=furniture&group=6"| 403
31| "/catalog/list.php?cat=2&view=all"| 403
32| "/index.php?section=home&source=legacy"| 403
33| "/department.asp?dept=04"| 404
34| "/product-detail.asp?ID=1047&ref=category"| 404
35| "/product-detail.asp?ID=1042&ref=category"| 404
36| "/product-detail.asp?ID=1052&ref=category"| 404
37| "/product-detail.asp?ID=1062&ref=category"| 404
38| "/product-detail.asp?ID=1057&ref=category"| 404
39| "/product-detail.asp?ID=1067&ref=category"| 404
40| "/product.aspx?sku=OE-1046"| 404
41| "/product.aspx?sku=OE-1051"| 403
42| "/product.aspx?sku=OE-1056"| 403
43| "/product.aspx?sku=OE-1061"| 403
44| "/product.aspx?sku=OE-1071"| 403
45| "/product.aspx?sku=OE-1066"| 403
46| "/shop/product.php?product_id=1044"| 403
47| "/shop/product.php?product_id=1049"| 403
48| "/shop/product.php?product_id=1054"| 403
49| "/shop/product.php?product_id=1059"| 403
50| "/shop/product.php?product_id=1064"| 403
51| "/shop/product.php?product_id=1069"| 403

Interpretation: The tests returned 33 HTTP 404 responses and 17 HTTP 403 responses. No redirects were observed. These are responses from the current Vercel host only and do not establish historical responses from the simulated former website.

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

3. Internal Crawl and Orphan-Page Findings

Twelve blog URLs were selected for orphan-page investigation.

Confirmed orphan

URL: "/blog/oak-furniture-care-basics/"

Evidence: Internal_38, row 47:

- HTTP Status: 200 OK
- Indexability: Indexable
- Inlinks: 0
- Unique Inlinks: 0
- Outlinks: 7
- Unique Outlinks: 6

Diagnosis: This page is accessible and indexable but has no incoming internal links in the recorded crawl. It is therefore a confirmed orphan in this crawl.

Remaining eleven orphan candidates

The other eleven URLs were investigated using the available crawl exports and spreadsheet searches. However, individual status, indexability, Inlinks, and Unique Inlinks evidence has not yet been recorded for each page.

They are therefore classified as orphan candidates, not individually confirmed orphans.

Conclusion: The current evidence confirms one orphan page and identifies eleven additional candidates requiring page-level crawl-metric verification.

4. Important distinction: inbound vs outbound links

A page can link out to other pages and still be an orphan. Outlinks count links leaving the page; Inlinks count links pointing into it. Orphan status is based on the absence of incoming internal links, not the absence of outgoing links.

5. Supporting evidence and deliverables
6. 
Oak_Elm_Task_2_SEO_Migration_Diagnosis.xlsx – working audit workbook and update log.

internal_all.csv – original Screaming Frog Internal links exported and committed to GitHub repository.

all_inlinks.csv – original Screaming Frog All Inlinks exported and commited to GitHub repository.

10-Dec-2.csv – original Screaming Frog All Inlinks re-crawl exported and committed to GitHub repository.

Do not create substitute CSVs from workbook tabs and label them as original Screaming Frog exports. Add the CSV links below only after the actual exports have been uploaded to GitHub.
 
9. Capture the page-level status, indexability, Inlinks, and Unique Inlinks values for the remaining 11 orphan candidates.
Ensure the workbook lists each of the 50 tested legacy paths with its observed current-host status (33 HTTP 404 and 17 HTTP 403).
   

11. Conclusion

The current evidence establishes one page-level confirmed orphan (/blog/oak-furniture-care-basics/) and 11 additional orphan candidates requiring individual crawl-metric confirmation. The 50 legacy-path checks show 33 HTTP 404 and 17 HTTP 403 responses on the current Vercel host, with no redirects observed; these results are limited by the simulated migration's lack of an original legacy host.
