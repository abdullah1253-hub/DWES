import json
from pathlib import Path
from flask import Flask, render_template, request, session
from flask_session import Session

app = Flask(__name__)


app.config["SESSION_TYPE"] = "filesystem"
app.secret_key = "aaaa"
Session(app)

RUTA_DATOS = Path(__file__).resolve().parent.parent / "data" / "moviles.json"
with RUTA_DATOS.open(encoding="utf-8") as f:
    MOVILES = json.load(f)

def buscar_movil(nombre):
    for movil in MOVILES:
        if movil["nombre"] == nombre:
            return movil
    return None


@app.route("/", methods = ["GET", "POST"])
def listado():
    if request.method == "POST":
        movil = request.form.get("movil")
        lista = session.get("lista", [])

        if movil in lista:
            lista.remove(movil)
        else:
            if not buscar_movil(movil):
                return render_template("listado.html", moviles = MOVILES, error = "El movil no existe")
            if len(lista) >= 4:
                return render_template("listado.html", moviles = MOVILES, error = "No puede haber mas de 4")
            lista.append(movil)

        session["lista"] = lista

    return render_template("listado.html", moviles=MOVILES)


@app.route("/comparador")
def comparador():
    return render_template("comparador.html", moviles=[])


if __name__ == "__main__":
    app.run(debug=True, port=8000)
