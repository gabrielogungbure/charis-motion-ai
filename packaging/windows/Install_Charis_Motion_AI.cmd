@echo off
setlocal
set "DEST=%LOCALAPPDATA%\Charis Motion AI"
if not exist "%~dp0Charis_Motion_AI.html" (
  echo Extract the whole ZIP before running this installer.
  pause
  exit /b 1
)
if not exist "%DEST%" mkdir "%DEST%"
copy /Y "%~dp0Charis_Motion_AI.html" "%DEST%\Charis_Motion_AI.html" >nul || goto fail
copy /Y "%~dp0Uninstall_Charis_Motion_AI.cmd" "%DEST%\Uninstall_Charis_Motion_AI.cmd" >nul || goto fail
powershell.exe -NoLogo -NoProfile -Command "$ErrorActionPreference='Stop'; $target=Join-Path $env:LOCALAPPDATA 'Charis Motion AI\Charis_Motion_AI.html'; $shell=New-Object -ComObject WScript.Shell; foreach($folder in @([Environment]::GetFolderPath('DesktopDirectory'),[Environment]::GetFolderPath('Programs'))){if($folder -and (Test-Path -LiteralPath $folder)){$shortcut=$shell.CreateShortcut((Join-Path $folder 'Charis Motion AI.lnk'));$shortcut.TargetPath=$target;$shortcut.Description='Charis Motion AI simulation lab';$shortcut.Save()}}"
if errorlevel 1 echo Application installed. Shortcuts could not be created; open the HTML file in "%DEST%".
echo Charis Motion AI installed. Opening your default browser...
start "" "%DEST%\Charis_Motion_AI.html"
exit /b 0
:fail
echo Installation failed. You can still open Charis_Motion_AI.html directly.
pause
exit /b 1
