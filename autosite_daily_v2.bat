@echo off
REM Autosite Tendencias - ciclo diario (contenido + diseño)
setlocal ENABLEDELAYEDEXPANSION

set "PROJECT_DIR=C:\Users\Cristian\Documents\programmatic_site_starter"
set "SITE_NAME=Autosite Tendencias"
set "BASE_URL=https://pintocristian906-bot.github.io/glowing-guacamole"
set "LIMIT=80"
set "PY=C:\Users\Cristian\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"

cd /d "%PROJECT_DIR%" || (echo [ERROR] No existe %PROJECT_DIR% && exit /b 1)

echo [0/4] Ajustando diseño...
"%PY%" autodesign.py || exit /b 1

echo [1/4] Generando contenido por tendencias...
"%PY%" auto_pipeline.py --site-name "%SITE_NAME%" --base-url "%BASE_URL%" --limit %LIMIT% || exit /b 1

echo [2/4] Preparando carpeta docs/ para GitHub Pages...
"%PY%" deploy_to_docs.py --source site --target docs || exit /b 1

echo [3/4] Commit/push si hay cambios...
git add -A
git diff --quiet && echo [INFO] Sin cambios para publicar. && exit /b 0
git commit -m "auto: update tendencias + diseño"
git push

echo [OK] Publicado.
exit /b 0
