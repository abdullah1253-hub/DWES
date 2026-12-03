# Ejercicio 3 · Tres en raya

Dos jugadores se turnan en el mismo navegador para jugar al tres en raya. Empieza X. Gana quien completa una fila, una columna o una diagonal; si se llena el tablero sin ganador, es empate. Un marcador cuenta las partidas de cada jugador y los empates.

Mira la demo: tu aplicación tiene que hacer lo mismo. El aspecto es libre.

![Demo de la aplicación](demo.gif)

## Rutas

| Ruta | Método | Qué hace |
|---|---|---|
| `/` | GET | Muestra el tablero y el marcador. Si no hay partida en la sesión, la crea. |
| `/jugar` | POST | Pone la ficha del turno en una casilla y vuelve a `/`. |
| `/nueva` | POST | Empieza otra partida y vuelve a `/`. |
| `/reiniciar` | POST | Borra la partida y el marcador y vuelve a `/`. |

## Qué tiene que hacer

* **Tablero.** Tres filas de tres casillas. Las libres se pueden pulsar; las ocupadas muestran su ficha.
* **Turnos.** Encima del tablero se ve de quién es el turno. Empieza X y se van alternando.
* **Fin de partida.** Cuando alguien gana, se muestra *¡Gana X!* o *¡Gana O!* y se resaltan las tres casillas de la línea. Si es empate, se muestra *Empate*. En los dos casos ya no se puede pulsar ninguna casilla.
* **Errores al jugar.** Una casilla que no existe, una casilla ocupada o una partida terminada. Se vuelve a mostrar el tablero con el mensaje de error y código _400_.
* **Marcador.** Victorias de X, victorias de O y empates. Suma al acabar cada partida.
* **Nueva partida.** Vacía el tablero y conserva el marcador.
* **Reiniciar marcador.** Borra el marcador y el tablero.
* **Sesión.** El tablero y el marcador se guardan en la sesión:
    * En el servidor, con Flask-Session y ficheros.
    * Solo se guarda lo mínimo para que la aplicación haga lo que se pide: nada que se pueda calcular a partir de otro dato guardado.
    * Lo que ya está en la sesión no se pasa a la plantilla en variables de `render_template`: la plantilla lo lee de `session`.
* La aplicación arranca desde su raíz con `python -m app.main`.
