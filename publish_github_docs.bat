@echo off
setlocal ENABLEDELAYEDEXPANSION

echo ================================
echo Publicar sitio en GitHub Pages
echo Rama: main   Carpeta: docs/
echo ================================
echo.

REM --- Pedir datos mínimos ---
set /p SITENAME=Nombre visible del sitio (ej: Mi Sitio): 
set /p BASEURL=URL base publica exacta (ej: https://tuusuario.github.io/tu-repo): 
set /p REPOURL=URL del repositorio Git (HTTPS) (ej: https://github.com/tuusuario/tu-repo.git): 

echo.
echo [1/4] Instalando dependencias...
pip install -r requirements.txt || goto :eof

echo.
echo [2/4] Generando sitio...
python generate_site.py --site-name "%SITENAME%" --base-url "%BASEURL%" || goto :eof

echo.
echo [3/4] Preparando carpeta docs/ para GitHub Pages...
python deploy_to_docs.py --source site --target docs || goto :eof

echo.
echo [4/4] Publicando en GitHub...
if not exist .git (
  git init
)
git add -A
git commit -m "Publicacion inicial" 2>nul

REM configurar main
git branch -M main

REM configurar remoto origin
git remote remove origin 2>nul
git remote add origin "%REPOURL%"

git push -u origin main || goto :eof

echo.
echo ==============================================
echo Listo. Ahora en GitHub:
echo 1) Abrí Settings -> Pages
echo 2) "Build and deployment": Source = "Deploy from a branch"
echo    Branch = "main", Folder = "/docs"
echo 3) Guardar. Espera 2-5 minutos.
echo 4) Tu sitio quedará en la URL: %BASEURL%
echo ==============================================
pause
