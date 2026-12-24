from flask import Flask, render_template, request, redirect, url_for, session
from database import get_db_connection, init_db
from config import SECRET_KEY
import sqlite3
from werkzeug.security import (generate_password_hash, check_password_hash)


app = Flask(__name__)
init_db()
app.secret_key = "SECRET_KEY"

@app.route("/")
def index():
    
    connection = get_db_connection()

    try:
        articles = connection.execute("SELECT articles.id, articles.title, articles.content, users.username FROM articles JOIN users ON articles.user_id = users.id").fetchall()
        return render_template("index.html", articles = articles)
    finally:
        connection.close()



@app.route("/sign_in")
def sign_in():
    return render_template("sign_in.html")

@app.route("/sign_up")
def sign_up():
    return render_template("sign_up.html")



@app.route("/make_sign_up", methods = ["POST"])
def make_sign_up():
    username = request.form.get("username_f")
    password = request.form.get("password_f")
    email = request.form.get("email_f")

    password_hash = generate_password_hash(password)

    connection = get_db_connection()

    try:
        connection.execute("INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)", (username, email, password_hash))
        connection.commit()
        return "reginsteration successful!"

    except sqlite3.IntegrityError:
        return "this email already registered."
    finally:
        connection.close()



@app.route("/check_sign_in", methods = ["POST"])
def check_sign_in():

    username = request.form.get("username_f")
    password = request.form.get("password_f")

    connection = get_db_connection()

    try:
        user = connection.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            return render_template("make_article.html", User = user["id"])
        return "username or password is incorrect."
    finally:
        connection.close()


@app.route("/make_article", methods = ["POST"])
def make_article():
    
    title = request.form.get("title_f")
    content = request.form.get("content_f")
    user_id = session["user_id"]

    connection = get_db_connection()

    try:
        connection.execute("INSERT INTO articles (title, content, user_id) VALUES (?, ?, ?)", (title, content, user_id))
        connection.commit()
        return "articles created successfuly."
    finally:
        connection.close()


if __name__ == "__main__":
    app.run(debug = True)
