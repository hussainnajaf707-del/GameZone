@echo off
cd /d "C:\Users\A.K Com\Documents\GameZone"
call venv\Scripts\activate.bat
start "" python gamezone.py
timeout /t 3 >nul
start "" http://127.0.0.1:5000