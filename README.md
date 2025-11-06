# Programmatic Micro‑Site Starter (ES)

Genera un sitio estático con páginas SEO (plantillas útiles), `sitemap.xml`, `robots.txt` y `feed.xml`.
Pensado para monetizar **de forma ética** con anuncios/afiliados (tráfico real). **No** automatiza clics ni tráfico.

## Requisitos
- Python 3.9+ (probado en 3.12)
- `pip install -r requirements.txt`

## Uso rápido
```bash
python generate_site.py --site-name "Tu Marca" --base-url "https://tusitio.com"
```
- Edita `topics.csv` para tu nicho (una línea por página).
- Re‑ejecuta el script para regenerar `site/`.

## Despliegue sugerido (gratuito)
- **GitHub Pages** (static hosting)
- **Netlify** / **Vercel** (arrastrar y soltar carpeta `site`)

## Monetización
- Inserta tu snippet de AdSense o afiliados en `templates/partials/ads.html` (no hagas clics propios, sigue políticas).
- Enfócate en nichos con intención de búsqueda informacional y long-tails.

## Estructura generada
```
site/
  index.html
  <slug> / index.html
  sitemap.xml
  robots.txt
  feed.xml
assets/
templates/
topics.csv
```

## Nota legal
Este starter promueve prácticas **legítimas**. No incluye ni permitirá prácticas fraudulentas (clic‑bots, scraping masivo sin permiso, spam).
