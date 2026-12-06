# InkSpace – Mini Blogging Website
Beginner Python Flask + SQLite CRUD project, intended for local use (no login/multi-user access).
## Run in VS Code (Windows)
1. Extract the ZIP and open the InkSpace folder in VS Code.
2. Open Terminal > New Terminal.
3. Run: `python -m pip install -r requirements.txt`
4. Run: `python app.py`
5. Open http://127.0.0.1:5000 in your browser.
If python is not recognized, try py instead. Stop the server with Ctrl+C.
## Features
Create, view, edit, delete and search blogs. SQLite automatically creates blogs.db.
## How it works
app.py handles routes and SQL queries; templates contain HTML and Jinja; static/style.css styles the pages.
CRUD = Create, Read, Update, Delete.
