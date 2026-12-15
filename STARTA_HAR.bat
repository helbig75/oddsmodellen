@echo off
chcp 65001 >nul
rem Engångsinstallation: GitHub-repo, API-nyckel, GitHub Pages och första körningen.
rem Går att köra igen, till exempel för att byta nyckel.
cd /d "%~dp0"
echo.
echo  ===== Oddsmodellen - installation =====
echo.

rem 1. Logga in på GitHub (öppnar webbläsaren första gången)
gh auth status >nul 2>&1
if errorlevel 1 (
  echo  Steg 1: Logga in på GitHub. Tryck Enter vid varje fråga och följ webbläsaren.
  gh auth login --hostname github.com --git-protocol https --web
  if errorlevel 1 goto fel
)
for /f %%u in ('gh api user -q .login') do set GHUSER=%%u
echo  Inloggad som %GHUSER%.

rem 2. Skapa det publika repot och ladda upp koden (bara första gången)
gh repo view %GHUSER%/oddsmodellen >nul 2>&1
if errorlevel 1 (
  echo  Steg 2: Skapar repot oddsmodellen och laddar upp ...
  gh repo create oddsmodellen --public --source . --remote origin --push
  if errorlevel 1 goto fel
) else (
  git push -u origin HEAD >nul 2>&1
)

rem 3. API-nyckeln
echo.
echo  Steg 3: Klistra in din nyckel från the-odds-api.com
echo  (högerklicka i det här fönstret för att klistra in) och tryck Enter:
set /p KEY=  Nyckel:
if "%KEY%"=="" goto fel
gh secret set ODDS_API_KEY --body "%KEY%" --repo %GHUSER%/oddsmodellen
if errorlevel 1 goto fel
setx ODDS_API_KEY "%KEY%" >nul
set ODDS_API_KEY=%KEY%
echo  Kontrollerar nyckeln (kostar inga krediter) ...
python -c "import sys;sys.path.insert(0,'python');import os;from odds_api import quota;u,r=quota(os.environ['ODDS_API_KEY']);print(f'  Nyckeln fungerar. Använt {u}, kvar {r} krediter denna månad.')"
if errorlevel 1 goto fel

rem 4. Slå på GitHub Pages (felmeddelande om den redan är på kan ignoreras)
gh api -X POST repos/%GHUSER%/oddsmodellen/pages -f build_type=workflow >nul 2>&1

rem 5. Första körningen
gh workflow run drift.yml --repo %GHUSER%/oddsmodellen
echo.
echo  ===== Klart =====
echo  Första körningen pågår (cirka 3-5 minuter). Följ den här:
echo    https://github.com/%GHUSER%/oddsmodellen/actions
echo  Appen för iPhone (spara som bokmärke / lägg till på hemskärmen):
echo    https://%GHUSER%.github.io/oddsmodellen/
echo.
pause
exit /b 0

:fel
echo.
echo  Något gick fel. Ta en skärmbild av fönstret och visa Claude.
pause
exit /b 1
