from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).with_name("blogs.db")

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, author TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

@app.route("/")
def home():
    q = request.args.get("q", "").strip()
    with connect() as conn:
        posts = conn.execute("SELECT * FROM posts WHERE title LIKE ? OR content LIKE ? ORDER BY id DESC", (f"%{q}%", f"%{q}%")).fetchall()
    return render_template("index.html", posts=posts, q=q)

@app.route("/post/<int:post_id>")
def view(post_id):
    with connect() as conn:
        post = conn.execute("SELECT * FROM posts WHERE id=?", (post_id,)).fetchone()
    if post is None:
        abort(404)
    return render_template("post.html", post=post)

@app.route("/write", methods=["GET", "POST"])
@app.route("/edit/<int:post_id>", methods=["GET", "POST"])
def write(post_id=None):
    with connect() as conn:
        post = conn.execute("SELECT * FROM posts WHERE id=?", (post_id,)).fetchone() if post_id else None
        if post_id and post is None:
            abort(404)
        if request.method == "POST":
            title, author, content = [request.form.get(k, "").strip() for k in ("title", "author", "content")]
            if not all([title, author, content]):
                return render_template("write.html", post=request.form, error="Please fill all fields.")
            if post_id:
                conn.execute("UPDATE posts SET title=?, author=?, content=? WHERE id=?", (title, author, content, post_id))
            else:
                conn.execute("INSERT INTO posts(title, author, content) VALUES(?,?,?)", (title, author, content))
            return redirect(url_for("home"))
    return render_template("write.html", post=post)

@app.post("/delete/<int:post_id>")
def delete(post_id):
    with connect() as conn:
        conn.execute("DELETE FROM posts WHERE id=?", (post_id,))
    return redirect(url_for("home"))

init_db()

if __name__ == "__main__":
    app.run()
