# Ejercicio 2 · Cuestionario

Un cuestionario de cultura general con una pregunta por página. Cada respuesta se guarda en la sesión al pasar a la siguiente, así que se puede volver atrás y ver o cambiar lo que se respondió. Al final se muestra cuántas se han acertado.

Mira la demo: tu aplicación tiene que hacer lo mismo. El aspecto es libre.

![Demo de la aplicación](demo.gif)

## Datos

Copia las preguntas en tu `app/main.py`. `correcta` es la posición de la opción buena, empezando en 0:

```python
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
```

## Rutas

| Ruta | Método | Qué hace |
|---|---|---|
| `/` | GET | Presentación con el botón *Empezar*, que lleva a la primera pregunta. |
| `/pregunta/<numero>` | GET | Muestra la pregunta `numero` (de 1 a 5). |
| `/pregunta/<numero>` | POST | Guarda la respuesta y pasa a la siguiente pregunta o, si es la última, al resultado. |
| `/resultado` | GET | Muestra el resultado. |
| `/reiniciar` | POST | Borra las respuestas y vuelve a `/`. |

## Qué tiene que hacer

* **Pregunta.** El texto, *Pregunta N de 5* y las opciones para elegir una. Vale cualquier control que envíe una sola respuesta: botones de radio (`<input type="radio">`) como en la demo, un desplegable (`<select>`), etc. El botón dice *Siguiente*, o *Ver resultado* en la última. Desde la segunda hay también un enlace *Anterior*.
* **Respuesta guardada.** Si la pregunta ya se respondió, su opción aparece elegida. Si se cambia y se pulsa *Siguiente*, se guarda la nueva.
* **Progreso.** Encima de la pregunta, un número por pregunta que lleva a ella. Se distinguen la actual y las ya respondidas.
* **Errores al responder.** No se ha elegido ninguna opción, o llega una que no existe. Se vuelve a mostrar la pregunta con el mensaje de error y código _400_. Una pregunta que no existe (`/pregunta/9`) da _404_.
* **Resultado.** *Has acertado N de 5* y una tabla con cada pregunta, la respuesta elegida (marcada como acierto o fallo) y la correcta. Si queda alguna pregunta sin responder, redirige a la primera que falte.
* **Volver a empezar.** Borra las respuestas y vuelve a la presentación.
* **Sesión.** Las respuestas se guardan en la sesión:
    * En el servidor, con Flask-Session y ficheros.
    * Solo se guarda lo mínimo para que la aplicación haga lo que se pide: nada que se pueda calcular a partir de otro dato guardado.
    * Lo que ya está en la sesión no se pasa a la plantilla en variables de `render_template`: la plantilla lo lee de `session`.
* La aplicación arranca desde su raíz con `python -m app.main`.
