@echo off
echo Starting Flask Server...

call venv\Scripts\activate
cd backend

set FLASK_APP=app.py
set FLASK_ENV=development

python app.py

pause
