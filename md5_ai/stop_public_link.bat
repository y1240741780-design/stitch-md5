@echo off
taskkill /IM cloudflared.exe /F >nul 2>nul
echo Public link tunnel stopped.
pause
