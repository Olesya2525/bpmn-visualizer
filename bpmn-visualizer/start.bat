cd /d %~dp0
start /B python backend\app.py
timeout /t 3 /nobreak >nul
start http://localhost:5000
timeout /t 1 /nobreak >nul
exit