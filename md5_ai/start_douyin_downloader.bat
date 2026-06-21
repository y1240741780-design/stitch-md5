@echo off
setlocal
cd /d "%~dp0"
echo Starting Douyin downloader service...
echo Service URL: http://127.0.0.1:8765
echo Download dir: %~dp0downloads
echo.
python "%~dp0douyin_downloader_server.py"
pause
