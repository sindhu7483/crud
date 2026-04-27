@echo off
echo Creating project structure...

mkdir supabase-crud
cd supabase-crud

mkdir backend
mkdir frontend

echo Creating backend files...
cd backend

type nul > app.py
type nul > .env
type nul > requirements.txt

cd ..

echo Creating frontend files...
cd frontend

type nul > index.html
type nul > style.css
type nul > script.js

cd ..

echo Creating virtual environment...
python -m venv venv

echo Creating run files...

type nul > run.bat
type nul > open_frontend.bat

echo Project structure created successfully!
pause