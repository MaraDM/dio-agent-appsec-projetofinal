"""App de LABORATORIO com uma falha proposital (SQL Injection).
Use apenas na sua maquina, para estudo. Nunca publique este codigo."""
import sqlite3
from flask import Flask, request

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form["usuario"]
    senha = request.form["senha"]
    conn = sqlite3.connect("lab.db")
    # FALHA: o SQL e montado juntando o que a pessoa digitou
    query = f"SELECT * FROM users WHERE usuario = '{usuario}' AND senha = '{senha}'"
    row = conn.execute(query).fetchone()
    return "Login OK" if row else "Login invalido"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
