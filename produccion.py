# produccion.py
# Sprint 4 - Órdenes de Producción

from persistence import load_json, save_json
from validators import non_empty, positive_int, unique_code
import inventario
import materias_primas
import productos

FILE = "produccion.json"

def cargar():
    return load_json(FILE, [])

def guardar(data):
    save_json(FILE, data)

def registrar():
    data = cargar()
    mats = materias_primas.cargar()
    prods = productos.cargar()

    print("\n=== Registrar Orden de Producción ===")

    while True:
        codigo = non_empty("Código: ")
        if unique_code(codigo, data, "codigo"):
            break
        print("⚠ Código repetido.")

    print("\nProductos disponibles:")
    for p in prods:
        print(f"{p['codigo']} - {p['nombre']}")

    cod_prod = non_empty("Código del producto a fabricar: ")
    prod = next((p for p in prods if p["codigo"] == cod_prod), None)
    if not prod:
        print("⚠ Producto no encontrado.")
        return

    cantidad = positive_int("Cantidad a producir: ")

    print("\nMaterias primas disponibles:")
    for m in mats:
        print(f"{m['codigo']} - {m['nombre']} (Stock: {m['stock']})")

    requeridas = []
    print("\nIngrese materias primas requeridas (vacío para terminar):")
    while True:
        cod_mat = input("Código materia prima: ").strip()
        if cod_mat == "":
            break
        mat = next((m for m in mats if m["codigo"] == cod_mat), None)
        if not mat:
            print(" No existe.")
            continue
        cant = positive_int("Cantidad requerida: ")
        requeridas.append({"codigo": cod_mat, "cantidad": cant})

    fecha_inicio = non_empty("Fecha de inicio (YYYY-MM-DD): ")
    fecha_fin_estimada = non_empty("Fecha de finalización estimada (YYYY-MM-DD): ")

    orden = {
        "codigo": codigo,
        "producto": cod_prod,
        "cantidad": cantidad,
        "materias": requeridas,
        "fecha_inicio": fecha_inicio,
        "fecha_fin_estimada": fecha_fin_estimada,
        "estado": "Pendiente"
    }

    data.append(orden)
    guardar(data)
    print("✅ Orden registrada.")

def listar():
    data = cargar()
    print("\n=== Órdenes de Producción ===")
    if not data:
        print("No hay registros.")
        return
    for o in data:
        print(f"{o['codigo']} - {o['producto']} (Estado: {o['estado']})")

def cambiar_estado():
    data = cargar()
    codigo = non_empty("Código de orden: ")
    orden = next((o for o in data if o["codigo"] == codigo), None)

    if not orden:
        print("⚠ No existe.")
        return

    print("Estados: Pendiente / En Proceso / Completada / Cancelada")
    nuevo = non_empty("Nuevo estado: ")

    # Si se completa, actualizar inventario
    if orden["estado"] != "Completada" and nuevo == "Completada":
        for m in orden["materias"]:
            inventario.sumar_materia(m["codigo"], -m["cantidad"])
        inventario.sumar_producto(orden["producto"], orden["cantidad"])

    orden["estado"] = nuevo
    guardar(data)
    print("✅ Estado actualizado.")
