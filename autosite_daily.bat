@echo off
REM Autosite Tendencias - actualización diaria por tendencias (Cristian)
REM Edita SOLO si cambiaste usuario, repo o ruta local.

setlocal ENABLEDELAYEDEXPANSION

REM ---- RUTAS Y PARAMS ----
set "PROJECT_DIR=C:\Users\Cristian\Documents\programmatic_site_starter"
set "SITE_NAME=Autosite Tendencias"
set "BASE_URL=https://pintocristian906-bot.github.io/glowing-guacamole"
set "LIMIT=80"

REM Python preferido (ajusta si usas otra versión)
set "PY=C:\Users\Cristian\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"

REM ---- EJECUCIÓN ----
cd /d "%PROJECT_DIR%" || (echo [ERROR] No existe %PROJECT_DIR% && exit /b 1)

echo [1/3] Generando contenido por tendencias...
"%PY%" auto_pipeline.py --site-name "%SITE_NAME%" --base-url "%BASE_URL%" --limit %LIMIT% || exit /b 1

echo [2/3] Preparando carpeta docs/ para GitHub Pages...
"%PY%" deploy_to_docs.py --source site --target docs || exit /b 1

echo [3/3] Haciendo commit/push solo si hay cambios...
git add -A
git diff --quiet && echo [INFO] Sin cambios para publicar. && exit /b 0
git commit -m "auto: update tendencias" || exit /b 1
git push || exit /b 1

echo [OK] Publicado correctamente.
exit /b 0
