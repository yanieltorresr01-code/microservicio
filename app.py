from flask import Flask, render_template

app = Flask(__name__)

# Datos
usuarios = [
    {"nombre": "Juan Perez", "correo": "juan@example.com"},
    {"nombre": "Ana Lopez", "correo": "ana@example.com"}
]

productos = [
    {"nombre": "Laptop", "precio": 1200.00, "disponible": True},
    {"nombre": "Monitor", "precio": 300.50, "disponible": False}
]

# Página principal
@app.route("/")
def index():
    return render_template("index.html")

# Página de usuarios
@app.route("/usuarios")
def mostrar_usuarios():
    return render_template("usuarios.html", usuarios=usuarios)

# Página de productos
@app.route("/productos")
def mostrar_productos():
    return render_template("productos.html", productos=productos)

if __name__ == "__main__":
    app.run(debug=True)