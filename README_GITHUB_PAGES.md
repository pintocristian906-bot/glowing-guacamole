# Publicar en GitHub Pages (main/docs) — Paso a paso

## Requisitos
- Tener cuenta en GitHub y un repositorio vacío creado.
- Tener instalado **Git** y **Python 3.12+** en Windows.

## Pasos rápidos (Windows)
1) Abrí una terminal en la carpeta del proyecto (donde están `generate_site.py` y `publish_github_docs.bat`).
2) Ejecutá: `publish_github_docs.bat`
3) Completá los 3 datos que pide:
   - **Nombre del sitio** (lo que ves en la web)
   - **Base URL** (ej: `https://tuusuario.github.io/tu-repo`)
   - **URL del repo** (ej: `https://github.com/tuusuario/tu-repo.git`)
4) El script va a:
   - Instalar dependencias
   - Generar `site/`
   - Copiar a `docs/` con `.nojekyll`
   - Hacer `git push` a `main`
5) En GitHub: **Settings → Pages → Build and deployment**
   - **Source** = *Deploy from a branch*
   - **Branch** = `main` y **Folder** = `/docs`
   - Guardar. Esperar 2–5 minutos.

Listo 🎉 Tu sitio quedará online en la **Base URL** que pusiste.
