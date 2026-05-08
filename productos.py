# productos.py
# Sprint 3 - Productos Finales

from persistence import load_json, save_json
from validators import non_empty, non_negative_float, positive_int, unique_code

FILE = "productos.json"

def cargar():
    return load_json(FILE, [])

def guardar(data):
    save_json(FILE, data)

def registrar():
    data = cargar()
    print("\n=== Registrar Producto Final ===")

    while True:
        codigo = non_empty("Código: ")
        if unique_code(codigo, data, "codigo"):
            break
        print("⚠ Código repetido.")

    nombre = non_empty("Nombre: ")
    descripcion = non_empty("Descripción: ")
    precio = non_negative_float("Precio de venta: ")
    stock = positive_int("Stock inicial: ")
    fecha_fabricacion = non_empty("Fecha de fabricación (YYYY-MM-DD): ")
    fecha_vencimiento = input("Fecha de vencimiento (YYYY-MM-DD, opcional): ").strip() or None

    item = {
        "codigo": codigo,
        "nombre": nombre,
        "descripcion": descripcion,
        "precio": precio,
        "stock": stock,
        "fecha_fabricacion": fecha_fabricacion,
        "fecha_vencimiento": fecha_vencimiento
    }

    data.append(item)
    guardar(data)
    print("Registrado.")

def listar():
    data = cargar()
    print("\n=== Productos Finales ===")
    if not data:
        print("No hay registros.")
        return
    for p in data:
        print(f"{p['codigo']} - {p['nombre']} (Stock: {p['stock']})")
