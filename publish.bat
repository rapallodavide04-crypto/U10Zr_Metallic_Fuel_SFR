@echo off
setlocal EnableExtensions
cd /d "%~dp0"
chcp 65001 >nul

echo ============================================================================
echo  U-10Zr Metallic Fuel for SFRs — Build Standalone, Export PDF ^& Publish
echo ============================================================================
echo.

echo [1/2] Generazione bundle standalone offline e docs\index.html...
python src\web-deck\build_standalone.py
if errorlevel 1 (
    echo.
    echo [ERRORE] build_standalone.py ha restituito un errore. Operazione interrotta.
    echo.
    pause
    exit /b 1
)
echo.

echo [2/2] Esportazione PDF 14 slide (1280x720)...
python src\web-deck\export_pdf.py
if errorlevel 1 (
    echo.
    echo [ERRORE] export_pdf.py ha restituito un errore. Operazione interrotta.
    echo.
    pause
    exit /b 1
)
echo.

echo ============================================================================
echo  Stato Git locale (git status -s):
echo ============================================================================
git status -s
echo.

set "CONFIRM="
set /p "CONFIRM=Vuoi fare git add, commit e push su GitHub? [S/N]: "
if /I not "%CONFIRM%"=="S" (
    echo.
    echo Push annullato. Build e PDF locali aggiornati correttamente.
    echo.
    pause
    exit /b 0
)

echo.
set "COMMIT_MSG="
set /p "COMMIT_MSG=Messaggio di commit (Invio per default): "
if not defined COMMIT_MSG (
    set "COMMIT_MSG=Update U-10Zr SFR presentation, standalone bundle & PDF"
)

echo.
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
    echo [INFO] Nessuna modifica da committare o errore in git commit.
    pause
    exit /b 1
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
