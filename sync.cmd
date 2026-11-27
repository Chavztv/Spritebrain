@echo off
rem SPRITEBRAIN sync - copies new and changed files from the working folders into I:\SPRITEBRAIN,
rem then saves a git snapshot. It never deletes anything here. Double-click to run.
setlocal
set B=I:\SPRITEBRAIN
set K=F:\dante\CLAUDE\herk-edit-kit\video-projects
set L=F:\dante\CLAUDE\chavzloop
set S=C:\Users\owner\.claude\skills
set O=/E /XO /R:1 /W:1 /NP /NJH /NJS /NDL /XD out node_modules .venv __pycache__ .git /XF *key*.txt *.env

echo == character ==
robocopy "%K%\_chavz-kit-higgsfield" "%B%\character\kit-default" %O%
robocopy "%K%\_chavz-kit-higgsfield-ny-knicks" "%B%\character\outfits\ny-knicks" %O%
robocopy "%K%\_chavz-kit-higgsfield-la-dodgers" "%B%\character\outfits\la-dodgers" %O%
robocopy "%K%\_chavz-kit-higgsfield-varsity-mm" "%B%\character\outfits\varsity-mm" %O%
robocopy "%L%\poses\kits" "%B%\character\poses" %O%
robocopy "%L%\poses\raw" "%B%\character\poses\_raw" %O%
echo == brand, grades, templates, voice ==
robocopy "%K%\_chavz-kit\brand" "%B%\brand" %O%
robocopy "%K%\_chavz-kit\grades" "%B%\grades" %O%
robocopy "%K%\_chavz-kit\template" "%B%\templates" %O%
copy /Y "%K%\_chavz-kit\elevenlabs-credits.json" "%B%\voice\elevenlabs-credits.json" >nul
echo == skills ==
robocopy "%S%\chavzscript" "%B%\skills\chavzscript" %O%
robocopy "%S%\chavzvideo" "%B%\skills\chavzvideo" %O%
robocopy "%S%\chavzmanager" "%B%\skills\chavzmanager" %O%
robocopy "%S%\social" "%B%\skills\social" %O%
robocopy "%S%\humanizer" "%B%\skills\humanizer" %O%
robocopy "%S%\chavzvideo\scripts" "%B%\tools" %O%
echo == loop reels ==
for /D %%P in ("%L%\0*") do call :proj "%%P" "%%~nxP"

echo == git snapshot ==
cd /d "%B%"
git add -A
git commit -q -m "sync %date% %time%" && echo Saved snapshot. || echo Nothing new to save.
echo == second copy on E: (everything: notes, snapshots, videos) ==
rem never deletes in the backup, so a mistake on I: cannot wipe it
robocopy "%B%" "E:\SPRITEBRAIN-backup" /E /R:1 /W:1 /NP /NJH /NJS /NDL /NFL /XD node_modules .obsidian .trash out __pycache__ /XF *key*.txt *.env
if errorlevel 8 (echo BACKUP TO E: FAILED) else (echo Backup on E: up to date.)
echo.
echo Done. Remember: update SPRITEBRAIN.md (projects log / change log) when something new is approved.
pause
goto :eof

:proj
rem Working folder NNN-<short>[-topic] -> projects\chavzloop-NNN-<short>
rem If a projects\chavzloop-NNN-* folder already exists, keep using it (001 -> chavzloop-001-screencast).
set N=%~2
set N=%N:~0,3%
set T=
for /D %%D in ("%B%\projects\chavzloop-%N%-*") do set T=%%D
if not defined T set T=%B%\projects\chavzloop-%~2
robocopy "%~1" "%T%" %O%
goto :eof
