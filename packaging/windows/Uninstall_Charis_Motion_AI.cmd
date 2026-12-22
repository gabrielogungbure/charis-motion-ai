@echo off
setlocal
set "DEST=%LOCALAPPDATA%\Charis Motion AI"
powershell.exe -NoLogo -NoProfile -Command "foreach($folder in @([Environment]::GetFolderPath('DesktopDirectory'),[Environment]::GetFolderPath('Programs'))){if($folder){$p=Join-Path $folder 'Charis Motion AI.lnk';if(Test-Path -LiteralPath $p){Remove-Item -LiteralPath $p -Force}}}"
if exist "%DEST%\Charis_Motion_AI.html" del /q "%DEST%\Charis_Motion_AI.html"
echo Application and shortcuts removed. Any exported run files were left untouched.
if /i "%~dp0"=="%DEST%\" (
  echo You may delete the remaining folder "%DEST%" after closing this window.
) else (
  if exist "%DEST%\Uninstall_Charis_Motion_AI.cmd" del /q "%DEST%\Uninstall_Charis_Motion_AI.cmd"
  if exist "%DEST%" rmdir "%DEST%" 2>nul
)
pause
