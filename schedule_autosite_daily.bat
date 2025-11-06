@echo off
REM Programa la tarea de Windows para correr autosite_daily.bat todos los días a las 10:00

set "TASK_NAME=AutositeTendenciasDaily"
set "SCRIPT=C:\Users\Cristian\Documents\programmatic_site_starter\autosite_daily.bat"

REM Verifica que el script exista
if not exist "%SCRIPT%" (
  echo [ERROR] No se encontró %SCRIPT%
  echo Copiá autosite_daily.bat a esa ruta y volvé a ejecutar este archivo.
  pause
  exit /b 1
)

REM Si la tarea ya existe, la reemplazamos
schtasks /Query /TN "%TASK_NAME%" >NUL 2>&1
if %ERRORLEVEL%==0 schtasks /Delete /TN "%TASK_NAME%" /F >NUL

REM Crea la tarea diaria a las 10:00 (horario de tu PC)
schtasks /Create /SC DAILY /ST 10:00 /TN "%TASK_NAME%" /TR "\"%SCRIPT%\"" /RL LIMITED

if %ERRORLEVEL%==0 (
  echo [OK] Tarea programada: %TASK_NAME% a las 10:00 todos los dias.
  echo Para cambiar la hora, edita este archivo y modifica /ST HH:MM
) else (
  echo [ERROR] No se pudo crear la tarea. Probablemente falta permiso o schtasks.
)

pause
