"""Versao corrigida: consulta parametrizada e senha com hash."""
import sqlite3
from flask import Flask, request
from werkzeug.security import check_password_hash

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form["usuario"]
    senha = request.form["senha"]
    conn = sqlite3.connect("lab.db")
    # Os valores vao separados do SQL, entao nunca viram codigo
    row = conn.execute(
        "SELECT senha_hash FROM users WHERE usuario = ?", (usuario,)
    ).fetchone()
    ok = row is not None and check_password_hash(row[0], senha)
    return "Login OK" if ok else "Login invalido"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
