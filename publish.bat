@echo off
setlocal EnableExtensions
cd /d "%~dp0"

set "TARGET_VARIANT=%~1"
if not defined TARGET_VARIANT set "TARGET_VARIANT=active"

echo ============================================================================
echo  U-10Zr Metallic Fuel for SFRs - Build Standalone, Export PDF ^& Publish
echo  Target variant: %TARGET_VARIANT%  (options: active, extended, revised, all)
echo ============================================================================
echo.

REM --- Rileva un interprete Python funzionante (evita l'alias Microsoft Store) ---
set "PY_CMD="

py -3 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=py -3"
)

if not defined PY_CMD (
    if exist "%LOCALAPPDATA%\Python\bin\python.exe" (
        "%LOCALAPPDATA%\Python\bin\python.exe" -c "import sys" >nul 2>&1
        if not errorlevel 1 set PY_CMD="%LOCALAPPDATA%\Python\bin\python.exe"
    )
)

if not defined PY_CMD (
    python -c "import sys" >nul 2>&1
    if not errorlevel 1 set "PY_CMD=python"
)

if not defined PY_CMD (
    python3 -c "import sys" >nul 2>&1
    if not errorlevel 1 set "PY_CMD=python3"
)

if not defined PY_CMD (
    echo [ERRORE] Python non trovato nel sistema.
    echo Verifica l'installazione di Python o gli alias in Impostazioni ^> App.
    echo.
    pause
    exit /b 1
)

echo [1/3] Generazione bundle standalone offline (exports\) e docs\ (%TARGET_VARIANT%)...
%PY_CMD% tools\deck-build\build_standalone.py --variant %TARGET_VARIANT%
if errorlevel 1 (
    echo.
    echo [ERRORE] build_standalone.py ha restituito un errore. Operazione interrotta.
    echo.
    pause
    exit /b 1
)
echo.

echo [2/3] Esportazione PDF slide 1280x720 in Rapallo_Davide_U10Zr_SFR\ (%TARGET_VARIANT%)...
%PY_CMD% tools\deck-build\export_pdf.py --variant %TARGET_VARIANT%
if errorlevel 1 (
    echo.
    echo [ERRORE] export_pdf.py ha restituito un errore. Operazione interrotta.
    echo.
    pause
    exit /b 1
)
echo.

echo [3/3] Generazione 00_Rapallo_Davide_U10Zr_Interactive_Web.pdf in Rapallo_Davide_U10Zr_SFR\...
%PY_CMD% tools\deck-build\export_launcher_pdf.py --mode dual
if errorlevel 1 (
    echo.
    echo [WARN] export_launcher_pdf.py saltato o fallito - es. segno non installato.
)
echo.

echo ============================================================================
echo  Stato Git locale (git status -s):
echo ============================================================================
git status -s
echo.

set "COMMIT_MSG="
set /p "COMMIT_MSG=Premi INVIO per push immediato (o scrivi messaggio / N per annullare): "

if /I "%COMMIT_MSG%"=="N" (
    echo.
    echo Push annullato. Build e PDF locali aggiornati correttamente.
    echo.
    pause
    exit /b 0
)

if not defined COMMIT_MSG (
    set "COMMIT_MSG=Update U-10Zr SFR presentation, standalone bundle & PDF"
)

echo.
set "HAS_CHANGES="
for /f "delims=" %%A in ('git status --porcelain') do set "HAS_CHANGES=1"

if defined HAS_CHANGES (
    echo Esecuzione git add -A ...
    git add -A
    if errorlevel 1 (
        echo [ERRORE] git add fallito.
        pause
        exit /b 1
    )

    echo Esecuzione git commit ...
    git commit -m "%COMMIT_MSG%"
    if errorlevel 1 (
        echo [ERRORE] git commit fallito.
        pause
        exit /b 1
    )
) else (
    echo [INFO] Nessuna modifica locale da committare. Verifico git push...
)

echo Esecuzione git push ...
git push
if errorlevel 1 (
    echo [ERRORE] git push fallito. Controlla connessione o credenziali Git.
    pause
    exit /b 1
)

echo.
echo [OK] Pubblicazione completata con successo!
echo.
pause
endlocal
