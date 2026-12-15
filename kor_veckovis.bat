@echo off
rem Lokal uppdatering (reserv till molnkörningen på GitHub). Se README_DRIFT.md.
rem Nyckeln läses från Windows-miljövariabeln ODDS_API_KEY. Saknas den hoppas oddshämtningen över.
set LIGOR=ALLA
cd /d "%~dp0python"
python odds_api.py %LIGOR% >> "..\reports\senaste_korning.txt" 2>&1
python step5_drift.py %LIGOR% >> "..\reports\senaste_korning.txt" 2>&1
