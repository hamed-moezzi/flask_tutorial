from flask import Flask, render_template, url_for, request

import sqlite3



app = Flask(__name__)


@app.route("/")
def index():

    return render_template("index.html", Cursor = cursor)


@app.route("/sign_in")
def sign_in():

    return render_template("sign_in.html")


@app.route("/check_sign_in", methods = ["POST"])

def check_sign_in():

    username = request.form.get("username_f")

    password = request.form.get("password_f")

    email = request.form.get("email_f")
    
    if username == "user" and password == "pass":

        return f"welcome in your page witn email: {email}."

    else:
        return "your username or password is incorrect."


@app.route("/sign_up")
def sign_up():

    return render_template("sign_up.html")


@app.route("/make_sign_up", methods = ["POST"])
def make_sign_up():

    username = request.form.get("username_f")

    password = request.form.get("password_f")

    email = request.form.get("email_f")

    """
    import username password email to database

    """
"""         """

""" 

this is database section that is separated 

by three double cotations

and is ....


"""


    connection = sqlite3.connect("blog.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute("""
              CREATE TABLE IF NOT EXISTS users (
              id INTEGER PRIMERY KEY,
              username TEXT NOT NULL,
              email TEXT NOT NULL UNIQUE,
              password_hash TEXT NOT NULL
              )
              """)

    cursor.execute("""
              CREATE TABLE IF NOT EXISTS articles (
              id INTEGER PRIMERY KEY,
              title TEXT NOT NULL,
              content TEXT NOT NULL,
              user_id INTEGER NOT NULL,
              FOREIGN KEY (user_id) REFERENCES 
              users(id)
              )
              """)



"""

these are functions and 

decorators to 

hande site that are separated by ...


"""



"""         """
    cursor.execute("INSERT INTO users (username, email, password_hash) VALUE (?, ?, ?)", (username, email, password))

    user_id = cursor.lastrowid

    connection.commit()

    return f"your username and password frequently is {username}, {password}, {email}"


if __name__ == "__main__":

    app.run(debug = True)
