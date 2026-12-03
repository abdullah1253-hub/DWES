from flask import Flask, render_template, request, redirect, url_for, session
from flask_session import Session

app = Flask(__name__)
app.secret_key = "abcd"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

PRODUCTOS = [
    {"nombre": "Leche entera 1 L", "precio": 1.05},
    {"nombre": "Pan de barra", "precio": 0.65},
    {"nombre": "Huevos (docena)", "precio": 2.40},
    {"nombre": "Manzanas 1 kg", "precio": 2.10},
    {"nombre": "Arroz 1 kg", "precio": 1.35},
    {"nombre": "Aceite de oliva 1 L", "precio": 8.95},
    {"nombre": "Café molido 250 g", "precio": 3.20},
    {"nombre": "Yogur natural (4)", "precio": 1.15},
]


@app.route("/", methods =["GET", "POST"])
def catalogo():
    if request.method == "POST":



        return render_template("catalogo.html", productos=PRODUCTOS)


@app.route("/carrito", methods = ["GET"])
def carrito():
    render_template

@app.route("/carrito/quitar", methods = ["POST"])
def quitar():
    render_template

@app.route("/carrito/vaciar", methods = ["POST"])
def vaciar():
    render_template

if __name__ == "__main__":
    app.run(debug=True)