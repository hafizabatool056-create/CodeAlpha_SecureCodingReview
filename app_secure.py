# app_secure.py  (key fixes applied)
import os, re, sqlite3, subprocess
import bcrypt
from flask import Flask, request, abort
 
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["APP_SECRET_KEY"]      # from environment
 
@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("username", "")
    pwd = request.form.get("password", "").encode()
    db = sqlite3.connect("users.db")
    row = db.execute("SELECT pw FROM users WHERE name=?", (user,)).fetchone()  # parameterised
    if row and bcrypt.checkpw(pwd, row[0]):
        return "ok"
    return "denied", 401
 
@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    if not re.fullmatch(r"[A-Za-z0-9.\-]{1,253}", host):      # allow-list validation
        abort(400)
    out = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True, timeout=5)
    return out.stdout
 
if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1")
