# Ejercicio 1A · Carrito del supermercado

Un supermercado quiere vender por internet. El cliente añade productos al carrito desde el catálogo, consulta lo que lleva y puede quitar productos de uno en uno o vaciar el carrito entero. De cada producto solo se puede llevar una unidad.

Mira la demo: tu aplicación tiene que hacer lo mismo. El aspecto es libre.

![Demo de la aplicación](demo.gif)

## Datos

Copia el catálogo en tu `app/main.py`:

```python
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
```

## Rutas

| Ruta | Método | Qué hace |
|---|---|---|
| `/` | GET | Muestra el catálogo. |
| `/` | POST | Añade un producto al carrito o, si ya estaba, lo quita. |
| `/carrito` | GET | Muestra el carrito. |
| `/carrito/quitar` | POST | Quita un producto del carrito y vuelve al carrito. |
| `/carrito/vaciar` | POST | Vacía el carrito y vuelve al carrito. |

## Qué tiene que hacer

* **Catálogo.** Una tarjeta por producto con su nombre, su precio (`1,05 €`) y un botón. Si el producto no está en el carrito, el botón dice *Añadir*; si ya está, dice *Quitar del carrito* y al pulsarlo lo quita.
* **Errores.** Un producto que no existe. Se vuelve a mostrar el catálogo con el mensaje de error y código _400_.
* **Cabecera.** En todas las páginas, los enlaces *Productos* y *Carrito (N)*, donde N es el número de productos del carrito.
* **Carrito.** Una tabla con producto y precio, y el total al final. Cada fila tiene un botón *Quitar*. Debajo, el botón *Vaciar carrito*. Si está vacío, se muestra *El carrito está vacío*.
* **Sesión.** El carrito se guarda en la sesión:
    * En el servidor, con Flask-Session y ficheros.
    * Solo se guarda lo mínimo para que la aplicación haga lo que se pide: nada que se pueda calcular a partir de otro dato guardado.
    * Lo que ya está en la sesión no se pasa a la plantilla en variables de `render_template`: la plantilla lo lee de `session`.
* La aplicación arranca desde su raíz con `python -m app.main`.
