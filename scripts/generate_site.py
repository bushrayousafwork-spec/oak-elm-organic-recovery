#!/usr/bin/env python3
"""
Oak & Elm Furniture - simulated migration site generator.

Run from the repository root:
    python scripts/generate_site.py

Creates:
  docs/                 Static website for Vercel
  url-map.csv           Old-to-new URL map
  generation-summary.txt  Counts and generation notes

All names, prices and copy are fictional and generated for SEO practice.
"""
from __future__ import annotations

import csv
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_DIR = ROOT / "docs"
MAP_FILE = ROOT / "url-map.csv"
SUMMARY_FILE = ROOT / "generation-summary.txt"
SITE_BASE = "https://oak-elm-organic-recovery.vercel.app"

CATEGORIES = [
    ("Bedroom Furniture", "bedroom-furniture", "Furniture designed for calm, practical bedrooms."),
    ("Living Room Furniture", "living-room-furniture", "Comfortable pieces for everyday living spaces."),
    ("Dining Furniture", "dining-furniture", "Tables and chairs for meals and gatherings."),
    ("Office Furniture", "office-furniture", "Functional furniture for focused work."),
    ("Storage Furniture", "storage-furniture", "Shelving and storage for organised rooms."),
    ("Outdoor Furniture", "outdoor-furniture", "Simple furniture for patios and outdoor spaces."),
]

PRODUCTS = [
    ("Oak Platform Bed", "oak-platform-bed", 1042, 289.00, 0),
    ("Walnut Bedside Table", "walnut-bedside-table", 1043, 89.00, 0),
    ("Upholstered Storage Bed", "upholstered-storage-bed", 1044, 349.00, 0),
    ("Pine Bedroom Dresser", "pine-bedroom-dresser", 1045, 219.00, 0),
    ("Compact Wardrobe", "compact-wardrobe", 1046, 399.00, 0),
    ("Linen Accent Chair", "linen-accent-chair", 1047, 159.00, 1),
    ("Three Seat Fabric Sofa", "three-seat-fabric-sofa", 1048, 699.00, 1),
    ("Round Coffee Table", "round-coffee-table", 1049, 129.00, 1),
    ("Low Media Console", "low-media-console", 1050, 249.00, 1),
    ("Wooden Side Table", "wooden-side-table", 1051, 79.00, 1),
    ("Extendable Dining Table", "extendable-dining-table", 1052, 549.00, 2),
    ("Solid Oak Dining Chair", "solid-oak-dining-chair", 1053, 119.00, 2),
    ("Six Seat Dining Set", "six-seat-dining-set", 1054, 899.00, 2),
    ("Round Bistro Table", "round-bistro-table", 1055, 189.00, 2),
    ("Upholstered Dining Bench", "upholstered-dining-bench", 1056, 149.00, 2),
    ("Writing Desk", "writing-desk", 1057, 229.00, 3),
    ("Ergonomic Task Chair", "ergonomic-task-chair", 1058, 199.00, 3),
    ("Two Drawer Office Desk", "two-drawer-office-desk", 1059, 279.00, 3),
    ("Open Office Bookcase", "open-office-bookcase", 1060, 169.00, 3),
    ("Compact Filing Cabinet", "compact-filing-cabinet", 1061, 139.00, 3),
    ("Tall Storage Cabinet", "tall-storage-cabinet", 1062, 319.00, 4),
    ("Five Shelf Bookcase", "five-shelf-bookcase", 1063, 149.00, 4),
    ("Woven Storage Basket", "woven-storage-basket", 1064, 39.00, 4),
    ("Entryway Shoe Bench", "entryway-shoe-bench", 1065, 119.00, 4),
    ("Modular Wall Shelves", "modular-wall-shelves", 1066, 99.00, 4),
    ("Garden Lounge Chair", "garden-lounge-chair", 1067, 179.00, 5),
    ("Outdoor Dining Table", "outdoor-dining-table", 1068, 429.00, 5),
    ("Woven Patio Sofa", "woven-patio-sofa", 1069, 599.00, 5),
    ("Folding Balcony Set", "folding-balcony-set", 1070, 229.00, 5),
    ("Outdoor Storage Box", "outdoor-storage-box", 1071, 129.00, 5),
]

POSTS = [
    ("How to Choose a Bed Frame", "how-to-choose-a-bed-frame"),
    ("Small Bedroom Storage Ideas", "small-bedroom-storage-ideas"),
    ("A Simple Guide to Sofa Fabrics", "guide-to-sofa-fabrics"),
    ("How to Style a Coffee Table", "style-a-coffee-table"),
    ("Choosing the Right Dining Table Size", "dining-table-size-guide"),
    ("Oak Furniture Care Basics", "oak-furniture-care-basics"),
    ("Setting Up a Comfortable Home Office", "comfortable-home-office"),
    ("Bookcase Styling for Beginners", "bookcase-styling-beginners"),
    ("Entryway Storage That Works", "practical-entryway-storage"),
    ("Making a Small Patio Feel Welcoming", "small-patio-furniture-guide"),
    ("Wood Finishes Explained", "wood-finishes-explained"),
    ("How to Measure a Room Before Buying", "measure-room-before-buying"),
    ("Furniture Layout Tips for Open Spaces", "open-plan-furniture-layout"),
]


def write_page(
    relative_path: str,
    title: str,
    description: str,
    body: str,
    page_type: str,
    page_name: str,
    old_url: str,
    rows: list[dict],
) -> None:
    """Write one HTML page and its URL-map row together."""
    destination = SITE_DIR / relative_path.lstrip("/")
    destination.parent.mkdir(parents=True, exist_ok=True)

    new_url = "/" + relative_path.lstrip("/")
    if new_url.endswith("index.html"):
        new_url = new_url[:-10]
    if not new_url.endswith("/"):
        new_url += "/"

    safe_title = html.escape(title)
    safe_description = html.escape(description)
    canonical = SITE_BASE.rstrip("/") + new_url

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title} | Oak &amp; Elm Furniture</title>
  <meta name="description" content="{safe_description}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{html.escape(canonical, quote=True)}">
</head>
<body>
  <header>
    <p><a href="/">Oak &amp; Elm Furniture</a></p>
    <nav aria-label="Main navigation">
      <a href="/categories/bedroom-furniture/">Bedroom</a> |
      <a href="/categories/living-room-furniture/">Living Room</a> |
      <a href="/categories/dining-furniture/">Dining</a> |
      <a href="/blog/">Journal</a>
    </nav>
  </header>
  <main>
    <h1>{safe_title}</h1>
    {body}
  </main>
  <footer><p>Oak &amp; Elm Furniture — fictional SEO practice store.</p></footer>
</body>
</html>
"""
    destination.write_text(page, encoding="utf-8")

    rows.append({
        "page_type": page_type,
        "page_name": page_name,
        "old_url": old_url,
        "new_url": new_url,
    })


def main() -> None:
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
    SITE_DIR.mkdir(parents=True)

    url_rows: list[dict] = []
    all_products = []

    # Homepage
    home_body = """
      <p>Explore practical furniture for bedrooms, living rooms, dining areas,
      home offices, storage and outdoor spaces.</p>
      <h2>Shop by category</h2><ul>
    """

    for name, slug, _ in CATEGORIES:
        home_body += (
            f'<li><a href="/categories/{slug}/">'
            f'{html.escape(name)}</a></li>'
        )

    home_body += (
        "</ul><p>Visit our "
        "<a href='/blog/'>"
        "furniture journal</a> for useful guides.</p>"
    )

    write_page(
        "index.html",
        "Furniture for Everyday Living",
        "Explore fictional Oak & Elm furniture categories, products and practical home guides.",
        home_body,
        "homepage",
        "Home",
        "/index.php?section=home&source=legacy",
        url_rows,
    )

    # Category pages
    for i, (name, slug, description) in enumerate(CATEGORIES, start=1):
        category_products = [
            p for p in PRODUCTS if p[4] == i - 1
        ]

        product_links = "".join(
            f'<li><a href="/products/{p[1]}/">'
            f'{html.escape(p[0])}</a> — ${p[3]:.2f}</li>'
            for p in category_products
        )

        body = (
            f"<p>{html.escape(description)}</p>"
            f"<h2>Products</h2><ul>{product_links}</ul>"
        )

        old_patterns = [
            f"/Furniture.aspx?CategoryID={i}&Sort=popular",
            f"/catalog/list.php?cat={i}&view=all",
            f"/Shop/{slug.upper()}/",
            f"/department.asp?dept={i:02d}",
            f"/Furniture/{slug}/?ref=nav",
            f"/browse.php?section=furniture&group={i}",
        ]

        old_url = old_patterns[i - 1]

        write_page(
            f"categories/{slug}/index.html",
            name,
            description,
            body,
            "category",
            name,
            old_url,
            url_rows,
        )

    # Product pages
    for idx, (name, slug, product_id, price, category_index) in enumerate(PRODUCTS):
        category_name, category_slug, _ = CATEGORIES[category_index]
        description = (
            f"{name} from the {category_name.lower()} collection."
        )

        body = f"""
          <p>{html.escape(description)} Designed for everyday use with a simple,
          versatile look.</p>
          <p><strong>Sample price:</strong> ${price:.2f}</p>
          <p><strong>Collection:</strong>
            <a href="/categories/{category_slug}/">{html.escape(category_name)}</a></p>
        """

        if idx % 5 == 0:
            old_url = (
                f"/product-detail.asp?ID={product_id}&ref=category"
            )
        elif idx % 5 == 1:
            old_url = f"/Products/Item{product_id}/"
        elif idx % 5 == 2:
            old_url = f"/shop/product.php?product_id={product_id}"
        elif idx % 5 == 3:
            old_url = f"/Furniture/Products/{slug.upper()}.HTML"
        else:
            old_url = f"/product.aspx?sku=OE-{product_id}"

        write_page(
            f"products/{slug}/index.html",
            name,
            description,
            body,
            "product",
            name,
            old_url,
            url_rows,
        )

        all_products.append({
            "name": name,
            "slug": slug,
            "id": product_id,
            "price": price,
            "category": category_name,
        })

    # Blog articles: 13 pages, no separate blog landing page.
    for idx, (title, slug) in enumerate(POSTS):
        description = f"A practical Oak & Elm guide: {title.lower()}."

        body = f"""
          <p>{html.escape(description)} This fictional article shares straightforward
          ideas to help readers plan a comfortable and useful home.</p>
          <h2>Start with your space</h2>
          <p>Measure the room, consider how the space is used, and choose pieces
          that leave enough room to move comfortably.</p>
          <p>Explore our <a href="/categories/storage-furniture/">storage furniture</a>
          and <a href="/categories/living-room-furniture/">living room collection</a>.</p>
        """

        # Contextual internal link to the previously confirmed orphan article.
        if slug == "wood-finishes-explained":
            body += (
                '<p>For more guidance, read our '
                '<a href="/blog/oak-furniture-care-basics/">'
                'Oak Furniture Care Basics</a> article.</p>'
            )

        contextual_links = {
            "comfortable-home-office": ("Bookcase Styling for Beginners", "bookcase-styling-beginners", "A well-organised workspace also benefits from practical bookcase storage. Explore our guide to"),
            "guide-to-sofa-fabrics": ("Furniture Layout Tips for Open Spaces", "open-plan-furniture-layout", "When choosing sofa fabrics, consider how the sofa will fit into your room. See our guide to"),
            "dining-table-size-guide": ("How to Measure a Room Before Buying", "measure-room-before-buying", "Before choosing a dining table, learn how to measure your available space in our guide to"),
            "bookcase-styling-beginners": ("Setting Up a Comfortable Home Office", "comfortable-home-office", "A bookcase can also support an organised workspace. Read our guide to"),
            "measure-room-before-buying": ("Choosing the Right Dining Table Size", "dining-table-size-guide", "Room measurements are especially useful when selecting a dining table. Continue with our guide to"),
            "oak-furniture-care-basics": ("Wood Finishes Explained", "wood-finishes-explained", "Understanding different wood finishes can help you care for furniture. Read our guide to"),
            "open-plan-furniture-layout": ("A Simple Guide to Sofa Fabrics", "guide-to-sofa-fabrics", "Sofa material is another important part of planning an open living space. Explore our guide to"),
            "practical-entryway-storage": ("Small Bedroom Storage Ideas", "small-bedroom-storage-ideas", "Smart storage choices can help throughout the home. See our ideas for"),
            "small-bedroom-storage-ideas": ("Entryway Storage That Works", "practical-entryway-storage", "For more practical storage inspiration, explore our guide to"),
            "small-patio-furniture-guide": ("Furniture Layout Tips for Open Spaces", "open-plan-furniture-layout", "Planning furniture placement matters outdoors too. Explore our guide to"),
            "style-a-coffee-table": ("A Simple Guide to Sofa Fabrics", "guide-to-sofa-fabrics", "A coffee table works best as part of a balanced living-room arrangement. Read our guide to"),
        }
        if slug in contextual_links:
            target_title, target_slug, intro = contextual_links[slug]
            body += (
                f'<p>{intro} '
                f'<a href="/blog/{target_slug}/">{html.escape(target_title)}</a>.</p>'
            )

        extra_links = {
            "open-plan-furniture-layout": ("Making a Small Patio Feel Welcoming", "small-patio-furniture-guide", "For ideas on arranging furniture in another type of space, explore"),
            "guide-to-sofa-fabrics": ("How to Style a Coffee Table", "style-a-coffee-table", "To complete your living-room arrangement, read our guide on"),
        }
        if slug in extra_links:
            target_title, target_slug, intro = extra_links[slug]
            body += (
                f'<p>{intro} '
                f'<a href="/blog/{target_slug}/">{html.escape(target_title)}</a>.</p>'
            )

        if idx % 4 == 0:
            old_url = f"/Blog/{slug}.html"
        elif idx % 4 == 1:
            old_url = (
                f"/articles.php?post={220 + idx}&category=home"
            )
        elif idx % 4 == 2:
            old_url = f"/Journal/{slug.upper()}/"
        else:
            old_url = f"/blog-post.asp?id={220 + idx}"

        write_page(
            f"blog/{slug}/index.html",
            title,
            description,
            body,
            "blog",
            title,
            old_url,
            url_rows,
        )
# Journal hub: discover all blog articles from one crawlable page
    journal_body = "<p>Explore all our practical furniture guides.</p><ul>"

    for post_title, post_slug in POSTS:
        journal_body += (
            f'<li><a href="/blog/{post_slug}/">'
            f'{html.escape(post_title)}</a></li>'
        )

    journal_body += "</ul>"

    write_page(
        "blog/index.html",
        "Furniture Journal",
        "Practical furniture guides, buying advice and home styling ideas.",
        journal_body,
        "blog_hub",
        "Furniture Journal",
        "",
        [],
    )

    # Write URL map
    with MAP_FILE.open(
        "w", newline="", encoding="utf-8-sig"
    ) as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=["page_type", "page_name", "old_url", "new_url"],
        )
        writer.writeheader()
        writer.writerows(url_rows)

    # Sitemap
    sitemap_urls = [
        SITE_BASE.rstrip("/") + row["new_url"]
        for row in url_rows
    ]

    sitemap_urls.append(SITE_BASE.rstrip("/") + "/blog/")

    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap += (
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    )

    for url in sitemap_urls:
        sitemap += (
            f"  <url><loc>{html.escape(url)}</loc></url>\n"
        )

    sitemap += "</urlset>\n"
    (SITE_DIR / "sitemap.xml").write_text(
        sitemap, encoding="utf-8"
    )
    # Robots.txt
    robots_txt = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {SITE_BASE.rstrip('/')}/sitemap.xml\n"
    )
    (SITE_DIR / "robots.txt").write_text(
        robots_txt,
        encoding="utf-8",
    )
    # Fictional sample data
    (SITE_DIR / "sample-data.json").write_text(
        json.dumps(
            {"generated": True, "products": all_products},
            indent=2,
        ),
        encoding="utf-8",
    )

    # Generation summary
    counts = {}
    for row in url_rows:
        counts[row["page_type"]] = (
            counts.get(row["page_type"], 0) + 1
        )

    summary = [
        "Oak & Elm Furniture - generation summary",
        f"Generated on: {date.today().isoformat()}",
        "Data status: Fictional sample content generated by scripts/generate_site.py",
        f"Total HTML pages: {len(url_rows)}",
        "Page counts: " + ", ".join(
            f"{k}={v}" for k, v in sorted(counts.items())
        ),
        f"URL map rows (excluding header): {len(url_rows)}",
        "Sitemap: docs/sitemap.xml",
        "Website output: docs/",
        "Hosting: Vercel. Canonical URLs and sitemap use the final Vercel domain.",
    ]

    SUMMARY_FILE.write_text(
        "\n".join(summary) + "\n",
        encoding="utf-8",
    )

    print(f"Generated {len(url_rows)} pages.")
    print(f"URL map: {MAP_FILE}")
    print(f"Website: {SITE_DIR}")
    print(f"Sitemap: {SITE_DIR / 'sitemap.xml'}")
    print(f"Summary: {SUMMARY_FILE}")


if __name__ == "__main__":
    main()
