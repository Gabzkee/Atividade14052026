from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

usuarios = [
    {
        "nome": "Gabriel Garcia",
        "email": "gabrielgfeige@email.com",
        "telefone": "(14) 99130-7214"
    },
    {
        "nome": "Naldo",
        "email": "naldo@email.com",
        "telefone": "(14) 99367-1414"
    },
    {
        "nome": "Mormandia",
        "email": "shaolinamantedeporcos@email.com",
        "telefone": "(14) 91431-3923"
    }
]

@app.route("/")
def inicio():
    return "API funcionando!"

@app.route("/usuarios")
def listar_usuarios():
    return jsonify(usuarios)

if __name__ == "__main__":
    app.run(debug=True)