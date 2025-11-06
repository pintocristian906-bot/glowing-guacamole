#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de micro‑sitio programático (estático) — Ético
Crea páginas desde topics.csv con plantillas Jinja2, sitemap, robots, feed.
Uso:
    python generate_site.py --site-name "Tu Marca" --base-url "https://tusitio.com"
"""
import argparse, csv, os, re, unicodedata, datetime, pathlib
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = pathlib.Path(__file__).parent.resolve()
TEMPLATES = ROOT / "templates"
ASSETS = ROOT / "assets"
SITE = ROOT / "site"

def slugify(value:str)->str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join([c for c in value if not unicodedata.combining(c)])
    value = value.lower()
    value = re.sub(r"[^a-z0-9\- ]+", "", value)
    value = value.strip().replace(" ", "-")
    value = re.sub(r"-{2,}", "-", value)
    return value or "pagina"

def read_topics(csv_path: pathlib.Path):
    rows = []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            topic = (r.get("Tema") or r.get("tema") or "").strip()
            cat = (r.get("Categoria") or r.get("categoria") or "").strip()
            if topic:
                rows.append({"cat": cat or "General", "topic": topic})
    return rows

def ensure_dirs():
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    # copy assets
    (SITE / "assets" / "style.css").write_bytes((ASSETS / "style.css").read_bytes())
    # copy static root files (e.g., Search Console verification)
    STATIC = ROOT / "static"
    if STATIC.exists():
        for p in STATIC.iterdir():
            if p.is_file():
                (SITE / p.name).write_bytes(p.read_bytes())

def build_pages(env, rows, site_name, base_url):
    pages = []
    now = datetime.datetime.utcnow()
    for i, r in enumerate(rows):
        title = r["topic"]
        description = f"Guía rápida sobre {title} con pasos, pros/contras y FAQ."
        core = title.split(":")[0].strip()
        slug = slugify(title)
        page_dir = SITE / slug
        page_dir.mkdir(parents=True, exist_ok=True)
        href = f"{slug}/index.html"
        relroot = "../"
        template = env.get_template("page.html")
        related = []
        # pick 3 related (previous/next)
        for j in range(i+1, min(i+4, len(rows))):
            rs = slugify(rows[j]["topic"])
            related.append({"title": rows[j]["topic"], "href": f"../{rs}/index.html"})
        # render
        html = template.render(
            site_name=site_name,
            base_url=base_url,
            title=title,
            description=description,
            core=core,
            related=related,
            relroot=relroot,
            current_path=f"/{href}",
            now=now,
            published_iso=(now - datetime.timedelta(days=len(rows)-i)).isoformat() + "Z",
            published_human=(now - datetime.timedelta(days=len(rows)-i)).strftime("%d %b %Y")
        )
        (page_dir / "index.html").write_text(html, encoding="utf-8")
        pages.append({"title": title, "href": href, "description": description, "slug": slug})
    return pages

def build_index(env, pages, site_name, base_url):
    tpl = env.get_template("index.html")
    html = tpl.render(
        site_name=site_name,
        base_url=base_url,
        pages=pages,
        relroot="",
        query=None,
        title=f"Inicio",
        description="Recopilación de recursos y guías rápidas.",
        current_path="/index.html",
        now=datetime.datetime.utcnow(),
        published_iso=datetime.datetime.utcnow().isoformat()+"Z",
    )
    (SITE / "index.html").write_text(html, encoding="utf-8")

def build_sitemap(base_url, pages):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    def loc(p): return base_url.rstrip("/") + p
    lines.append(f"  <url><loc>{loc('/index.html')}</loc></url>")
    for p in pages:
        lines.append(f"  <url><loc>{loc('/'+p['href'])}</loc></url>")
    lines.append("</urlset>")
    (SITE / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")

def build_robots(base_url):
    content = f"""User-agent: *
Allow: /
Sitemap: {base_url.rstrip('/')}/sitemap.xml
"""
    (SITE / "robots.txt").write_text(content, encoding="utf-8")

def build_feed(base_url, site_name, pages):
    now = datetime.datetime.utcnow().strftime("%a, %d %b %Y %H:%M:%S +0000")
    items = []
    for p in pages[:20]:
        items.append(f"""
  <item>
    <title>{p['title']}</title>
    <link>{base_url.rstrip('/')}/{p['href']}</link>
    <guid>{base_url.rstrip('/')}/{p['href']}</guid>
    <pubDate>{now}</pubDate>
    <description>{p['description']}</description>
  </item>
""")
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>{site_name}</title>
  <link>{base_url}</link>
  <description>Actualizaciones de {site_name}</description>
  <lastBuildDate>{now}</lastBuildDate>
{''.join(items)}
</channel>
</rss>
"""
    (SITE / "feed.xml").write_text(rss, encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site-name", required=True, help="Nombre visible del sitio")
    ap.add_argument("--base-url", required=True, help="URL base pública, ej: https://tusitio.com")
    ap.add_argument("--topics", default=str(ROOT / "topics.csv"), help="Ruta a topics.csv")
    args = ap.parse_args()

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(enabled_extensions=("html","xml"))
    )

    ensure_dirs()
    rows = read_topics(pathlib.Path(args.topics))
    if not rows:
        raise SystemExit("topics.csv está vacío o mal formateado")
    pages = build_pages(env, rows, args.site_name, args.base_url)
    build_index(env, pages, args.site_name, args.base_url)
    build_sitemap(args.base_url, pages)
    build_robots(args.base_url)
    build_feed(args.base_url, args.site_name, pages)
    print(f"[OK] Sitio generado en: {SITE} — páginas: {len(pages)}")

if __name__ == "__main__":
    main()
