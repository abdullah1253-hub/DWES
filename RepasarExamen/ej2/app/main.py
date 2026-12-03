from flask import Flask, redirect, render_template, request, session, url_for
from flask_session import Session


app = Flask(__name__)
app.secret_key= "abdc"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

PREGUNTAS = [
    {"texto": "¿Cuál es el planeta más grande del sistema solar?",
     "opciones": ["Marte", "Júpiter", "Saturno", "Neptuno"], "correcta": 1},
    {"texto": "¿Cuántos lados tiene un hexágono?",
     "opciones": ["5", "6", "7", "8"], "correcta": 1},
    {"texto": "¿Qué gas absorben las plantas para hacer la fotosíntesis?",
     "opciones": ["Oxígeno", "Nitrógeno", "Dióxido de carbono", "Hidrógeno"], "correcta": 2},
    {"texto": "¿En qué continente está Egipto?",
     "opciones": ["Asia", "África", "Europa"], "correcta": 1},
    {"texto": "¿Cuánto es 7 × 8?",
     "opciones": ["54", "56", "58", "64"], "correcta": 1},
]

@app.route("/")
def inicio():
    return render_template("inicio.html", total = len(PREGUNTAS))

@app.route("/pregunta/<int:numero>", methods = ["GET", "POST"])
def pregunta(numero):
    pregunta_actual = PREGUNTAS[numero-1]

    if request.method == "GET":
        return render_template("pregunta.html", pregunta = pregunta_actual, numero= numero)

    if request.method == "POST":
        respuesta = request.form.get("opcion", "")

        if respuesta == "":
            error = "no se introdujo ninguna respuesta"
        elif respuesta not in PREGUNTAS[numero-1].get("opciones"):
            error = "Respuesta no valida"

        if "respuestas" not in session:
            session["respuestas"] = [None, None, None, None,None]

        respuestas = session.get("respuestas")
        respuestas[numero -1] = respuesta
        session["respuestas"] = respuestas

        if (numero == len(PREGUNTAS)):
            return redirect(url_for("resultado"))
        return redirect(url_for("pregunta", numero = numero +1))

@app.route("/resultado")
def resultado():
    respuestas = session.get("respuestas", [])

    return render_template("resultado.html", respuestas = respuestas, preguntas = PREGUNTAS)



@app.route("/reiniciar", methods = ["POST"])
def reiniciar():
    session.clear()
    return redirect(url_for("inicio"))
    pass


if __name__ == "__main__":
    app.run(debug=True, port=8080)