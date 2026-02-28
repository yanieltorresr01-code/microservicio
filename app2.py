
from flask import Flask, request

app = Flask(__name__)

@app.route("/info")
def info():
    return {"app": "Sistema de Gestion de Tareas", "mensaje": "API funcionando correctamente"}

@app.route("/mensaje", methods=["POST"])
def mensaje():
    data = request.json
    return {"respuesta": f"Hola, recibí tu mensaje: {data['mensaje']}"}

if __name__ == "__main__":
    app.run(debug=True)