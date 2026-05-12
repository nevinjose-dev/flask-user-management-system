from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database table
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# Home page - show users
@app.route("/")
def index():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()

    return render_template("index.html", users=users)

# Add user
@app.route("/add", methods=["GET", "POST"])
def add_user():

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO users(name, email) VALUES (?, ?)",
            (name, email)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")

# Delete user
@app.route("/delete/<int:id>")
def delete_user(id):

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM users WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")

# Edit user
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_user(id):

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]

        cur.execute("""
        UPDATE users
        SET name=?, email=?
        WHERE id=?
        """, (name, email, id))

        conn.commit()
        conn.close()

        return redirect("/")

    cur.execute("SELECT * FROM users WHERE id=?", (id,))
    user = cur.fetchone()

    conn.close()

    return render_template("edit.html", user=user)

if __name__ == "__main__":
    app.run(debug=True)