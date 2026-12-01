# app_vulnerable.py  (intentionally insecure, for review only)
import sqlite3, hashlib, subprocess
from flask import Flask, request
 
app = Flask(__name__)
SECRET_KEY = "admin123"            # hardcoded secret
 
@app.route("/login", methods=["POST"])
def login():
    user = request.form["username"]
    pwd = hashlib.md5(request.form["password"].encode()).hexdigest()   # weak hash
    db = sqlite3.connect("users.db")
    q = f"SELECT * FROM users WHERE name='{user}' AND pw='{pwd}'"      # SQL injection
    return "ok" if db.execute(q).fetchone() else "denied"
 
@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)   # command injection
 
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")                                # debug exposed
