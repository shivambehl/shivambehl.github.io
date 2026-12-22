#!/usr/bin/env python3
"""Generate the published GitHub Pages site from src/."""

from __future__ import annotations

import datetime
import html
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SITE = "https://shivambehl.github.io"
BUILD_DATE = datetime.date.today().isoformat()
BUILD_RFC822 = datetime.datetime.combine(
    datetime.date.today(), datetime.time.min, tzinfo=datetime.timezone.utc
).strftime("%a, %d %b %Y %H:%M:%S +0000")

PAGES = [
    {
        "source": "index.html",
        "output": "index.html",
        "path": "/",
        "nav": "home",
        "title": "Shivam Behl · Software Engineer",
        "description": "Shivam Behl is a Software Engineer building dependable cloud services, backend platforms, and distributed systems.",
        "og_title": "Shivam Behl · Software Engineer",
        "og_description": "Building dependable cloud services, backend platforms, and distributed systems.",
        "json_ld": "home",
    },
    {
        "source": "about.html",
        "output": "about/index.html",
        "path": "/about/",
        "nav": "about",
        "title": "Portfolio · Shivam Behl",
        "description": "Selected backend, cloud-platform, and distributed-systems work by Shivam Behl, Software Engineer II at Microsoft.",
        "og_title": "Portfolio · Shivam Behl",
        "og_description": "Selected backend, cloud-platform, and distributed-systems work by Shivam Behl.",
        "json_ld": "about",
    },
    {
        "source": "posts.html",
        "output": "posts/index.html",
        "path": "/posts/",
        "nav": "posts",
        "title": "Writing · Shivam Behl",
        "description": "Technical writing by Shivam Behl on concurrency, parallelism, Go profiling, and backend engineering.",
        "og_title": "Writing · Shivam Behl",
        "og_description": "Technical writing on concurrency, parallelism, Go profiling, and backend engineering.",
        "json_ld": "",
    },
    {
        "source": "fashion-intelligence.html",
        "output": "about/projects/fashion-intelligence/index.html",
        "path": "/about/projects/fashion-intelligence/",
        "nav": "about",
        "title": "Fashion Intelligence System · Shivam Behl",
        "description": "A multi-modal fashion-trend prediction system using e-commerce data, NLP, and computer vision. Top 3 nationally in Flipkart GRiD.",
        "og_title": "Fashion Intelligence System · Shivam Behl",
        "og_description": "A multi-modal fashion-trend prediction system using e-commerce data, NLP, and computer vision.",
        "json_ld": "",
    },
    {
        "source": "narad.html",
        "output": "about/projects/narad/index.html",
        "path": "/about/projects/narad/",
        "nav": "about",
        "title": "NARAD · Shivam Behl",
        "description": "A social platform for disaster coordination, with Flask, SQL, and sentiment analysis; the work led to a 2021 SCIE publication.",
        "og_title": "NARAD · Shivam Behl",
        "og_description": "A social platform for disaster coordination, with Flask, SQL, and sentiment analysis.",
        "json_ld": "",
    },
]

REDIRECTS = [
    ("/posts/placeholder/", "/posts/", "Writing"),
    ("/about/projects/topsispy/", "/about/", "Portfolio"),
    ("/about/projects/fashioninteligence/", "/about/projects/fashion-intelligence/", "Fashion Intelligence System"),
    ("/about/experience/flipkart/", "/about/", "Portfolio"),
    ("/about/education/thapar/", "/about/", "Portfolio"),
    ("/about/education/rksdschool/", "/about/", "Portfolio"),
    ("/about/education/mvm/", "/about/", "Portfolio"),
    ("/categories/", "/", "Home"),
    ("/cool/", "/", "Home"),
    ("/about/page/1/", "/about/", "Portfolio"),
    ("/posts/page/1/", "/posts/", "Writing"),
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, content: str, written: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    written.append(str(path.relative_to(ROOT)))


def render(template: str, values: dict[str, str]) -> str:
    rendered = template
    for key, value in values.items():
        rendered = rendered.replace("{{" + key + "}}", value)
    return rendered


def nav_attrs(current: str) -> dict[str, str]:
    return {
        "nav_home": ' aria-current="page"' if current == "home" else "",
        "nav_about": ' aria-current="page"' if current == "about" else "",
        "nav_posts": ' aria-current="page"' if current == "posts" else "",
        "nav_current": current,
    }


def json_ld_block(kind: str) -> str:
    if kind == "home":
        payload = f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "WebSite",
        "@id": "https://shivambehl.github.io/#website",
        "url": "https://shivambehl.github.io/",
        "name": "Shivam Behl"
      }},
      {{
        "@type": "ProfilePage",
        "@id": "https://shivambehl.github.io/#profile",
        "url": "https://shivambehl.github.io/",
        "mainEntity": {{ "@id": "https://shivambehl.github.io/#shivam-behl" }},
        "dateModified": "{BUILD_DATE}"
      }},
      {{
        "@type": "Person",
        "@id": "https://shivambehl.github.io/#shivam-behl",
        "name": "Shivam Behl",
        "url": "https://shivambehl.github.io/",
        "jobTitle": "Software Engineer II",
        "worksFor": {{ "@type": "Organization", "name": "Microsoft" }},
        "sameAs": [
          "https://github.com/shivambehl",
          "https://www.linkedin.com/in/shivam1103/",
          "https://x.com/shivambehl_"
        ],
        "knowsAbout": [
          "Distributed systems",
          "Backend engineering",
          "Cloud services",
          "Observability",
          "Microservices",
          "Kubernetes"
        ]
      }}
    ]
  }}
  </script>"""
        return payload
    if kind == "about":
        payload = f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ProfilePage",
    "@id": "https://shivambehl.github.io/about/#profile",
    "url": "https://shivambehl.github.io/about/",
    "name": "Portfolio · Shivam Behl",
    "dateModified": "{BUILD_DATE}",
    "mainEntity": {{
      "@type": "Person",
      "@id": "https://shivambehl.github.io/#shivam-behl",
      "name": "Shivam Behl",
      "url": "https://shivambehl.github.io/",
      "jobTitle": "Software Engineer II",
      "worksFor": {{ "@type": "Organization", "name": "Microsoft" }},
      "sameAs": [
        "https://github.com/shivambehl",
        "https://www.linkedin.com/in/shivam1103/",
        "https://x.com/shivambehl_"
      ]
    }}
  }}
  </script>"""
        return payload
    return ""


def output_path_for_url(url_path: str) -> Path:
    relative = url_path.lstrip("/")
    if not relative:
        return ROOT / "index.html"
    return ROOT / relative / "index.html"


def build_pages(written: list[str]) -> None:
    base = read_text(SRC / "templates" / "base.html")
    header_tmpl = read_text(SRC / "templates" / "header.html")
    footer = read_text(SRC / "templates" / "footer.html")

    for page in PAGES:
        header = render(header_tmpl, nav_attrs(page["nav"]))
        canonical = SITE + page["path"]
        html_out = render(
            base,
            {
                "title": html.escape(page["title"], quote=True),
                "description": html.escape(page["description"], quote=True),
                "canonical": canonical,
                "og_title": html.escape(page["og_title"], quote=True),
                "og_description": html.escape(page["og_description"], quote=True),
                "og_url": canonical,
                "json_ld": json_ld_block(page["json_ld"]),
                "header": header,
                "content": read_text(SRC / "pages" / page["source"]).rstrip() + "\n",
                "footer": footer.rstrip() + "\n",
                "nav_current": page["nav"],
            },
        )
        write_text(ROOT / page["output"], html_out, written)


def build_redirects(written: list[str]) -> None:
    template = read_text(SRC / "pages" / "redirect.html")
    for source, destination, label in REDIRECTS:
        canonical = SITE + destination
        page = render(
            template,
            {
                "title": html.escape(f"Redirecting to {label}", quote=True),
                "canonical": canonical,
                "destination": destination,
                "destination_label": html.escape(label),
            },
        )
        write_text(output_path_for_url(source), page, written)


def build_sitemap(written: list[str]) -> None:
    urls = "\n".join(
        f"  <url><loc>{SITE}{page['path']}</loc><lastmod>{BUILD_DATE}</lastmod></url>"
        for page in PAGES
    )
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n"
        "</urlset>\n"
    )
    write_text(ROOT / "sitemap.xml", content, written)


def build_rss(written: list[str]) -> None:
    items = []
    for page in PAGES:
        link = SITE + page["path"]
        items.append(
            "    <item>\n"
            f"      <title>{html.escape(page['title'])}</title>\n"
            f"      <link>{link}</link>\n"
            f"      <guid>{link}</guid>\n"
            f"      <description>{html.escape(page['description'])}</description>\n"
            "    </item>"
        )
    content = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>Shivam Behl</title>\n"
        f"    <link>{SITE}/</link>\n"
        "    <description>Personal site and portfolio for Shivam Behl.</description>\n"
        "    <language>en</language>\n"
        f"    <lastBuildDate>{BUILD_RFC822}</lastBuildDate>\n"
        f'    <atom:link href="{SITE}/index.xml" rel="self" type="application/rss+xml" />\n'
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )
    write_text(ROOT / "index.xml", content, written)


def copy_discovery_files(written: list[str]) -> None:
    shutil.copyfile(SRC / "llms.txt", ROOT / "llms.txt")
    written.append("llms.txt")
    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        "Sitemap: https://shivambehl.github.io/sitemap.xml\n"
    )
    write_text(ROOT / "robots.txt", robots, written)


def main() -> None:
    os.chdir(ROOT)
    written: list[str] = []
    build_pages(written)
    build_redirects(written)
    build_sitemap(written)
    build_rss(written)
    copy_discovery_files(written)
    print("Wrote:")
    for path in written:
        print(f"  {path}")


if __name__ == "__main__":
    main()
