from flask import Flask, request, jsonify

app = Flask(__name__)


usuarios = []

# GET /info
@app.route("/info", methods=["GET"])
def info():
    return jsonify({
        "app": "Sistema de Gestión",
        "mensaje": "API funcionando correctamente"
    })

# POST /crear_usuario
@app.route("/crear_usuario", methods=["POST"])
def crear_usuario():
    data = request.json
    if not data or "nombre" not in data or "correo" not in data:
        return jsonify({"error": "Datos incompletos"}), 400
    
    usuario = {"nombre": data["nombre"], "correo": data["correo"]}
    usuarios.append(usuario)
    return jsonify({"mensaje": f"Usuario {data['nombre']} creado correctamente"})

# GET /usuarios
@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify({"usuarios": usuarios})

if __name__ == "__main__":
    app.run(debug=True)