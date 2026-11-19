import csv
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

from app.repositories import buscar_por_id

app = Flask(__name__)

CARPETA_DATOS = Path(__file__).resolve().parent.parent / "data"

# Regla de negocio: los niveles que ofrece el gimnasio.
NIVELES = ["iniciación", "intermedio", "avanzado"]


# ---------------------------------------------------------------------------
# Lectura de los CSV.
# ---------------------------------------------------------------------------





# ---------------------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------------------


@app.route("/")
def inicio():
    return redirect(url_for("listado_actividades"))


@app.route("/actividades")
def listado_actividades():
    nivel = request.args.get("nivel", "")
    actividades = []
    for actividad in leer_actividades():
        if nivel == "" or actividad["nivel"] == nivel:
            actividades.append(actividad)
    return render_template(
        "actividades.html", actividades=actividades, niveles=NIVELES, nivel=nivel
    )


@app.route("/actividades/<int:actividad_id>")
def detalle_actividad(actividad_id):
    actividad = None
    for candidata in leer_actividades():
        if candidata["id"] == actividad_id:
            actividad = candidata
    if actividad is None:
        abort(404)

    monitor = None
    for candidato in leer_monitores():
        if candidato["id"] == actividad["monitor_id"]:
            monitor = candidato

    return render_template("actividad.html", actividad=actividad, monitor=monitor)


@app.route("/monitores")
def listado_monitores():
    monitores = leer_monitores()
    return render_template("monitores.html", monitores=monitores)


@app.route("/monitores/<int:monitor_id>")
def detalle_monitor(monitor_id):
    monitor = buscar_por_id(monitor_id)
    if monitor is None:
        abort(404)

    return render_template(
        "monitor.html", monitor=monitor, actividades=monitor["actividades"]
    )


if __name__ == "__main__":
    app.run(debug=True, port=8001)
