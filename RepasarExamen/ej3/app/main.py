from flask import Flask, redirect, request, session, render_template, url_for
from flask_session import Session

app = Flask(__name__)
app.secret_key = "abcd"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)





@app.get("/")
def inicio():
    if "tablero" not in session:
        session["tablero"] = [""] * 9

    if "marcador" not in session:
        session["marcador"] = {"X":0, "O":0, "empates":0}

    return render_template("inicio.html")

@app.post("/jugar")
def jugar():
    casilla = request.form.get("casilla")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True, port=8080)




