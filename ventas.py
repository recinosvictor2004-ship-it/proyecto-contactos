# ventas.py
# Sprint 5 - Órdenes de Venta

from persistence import load_json, save_json
from validators import non_empty, positive_int, unique_code
import clientes
import productos
import inventario

FILE = "ventas.json"

def cargar():
    return load_json(FILE, [])

def guardar(data):
    save_json(FILE, data)

def registrar():
    data = cargar()
    cli = clientes.cargar()
    prods = productos.cargar()

    print("\n=== Registrar Orden de Venta ===")

    while True:
        codigo = non_empty("Código: ")
        if unique_code(codigo, data, "codigo"):
            break
        print("⚠ Código repetido.")

    print("\nClientes disponibles:")
    for c in cli:
        print(f"{c['codigo']} - {c['empresa']}")

    cod_cli = non_empty("Código cliente: ")
    cliente = next((c for c in cli if c["codigo"] == cod_cli), None)
    if not cliente:
        print("⚠ Cliente no encontrado.")
        return

    print("\nProductos disponibles:")
    for p in prods:
        print(f"{p['codigo']} - {p['nombre']} (Stock: {p['stock']})")

    items = []
    total = 0

    print("\nIngrese productos (vacío para terminar):")
    while True:
        cod_prod = input("Código producto: ").strip()
        if cod_prod == "":
            break
        prod = next((p for p in prods if p["codigo"] == cod_prod), None)
        if not prod:
            print("⚠ No existe.")
            continue
        cant = positive_int("Cantidad: ")
        subtotal = cant * prod["precio"]
        total += subtotal
        items.append({"codigo": cod_prod, "cantidad": cant, "subtotal": subtotal})

    fecha_creacion = non_empty("Fecha de creación (YYYY-MM-DD): ")
    fecha_entrega_estimada = non_empty("Fecha de entrega estimada (YYYY-MM-DD): ")

    orden = {
        "codigo": codigo,
        "cliente": cod_cli,
        "items": items,
        "total": total,
        "fecha_creacion": fecha_creacion,
        "fecha_entrega_estimada": fecha_entrega_estimada,
        "estado": "Pendiente"
    }

    data.append(orden)
    guardar(data)
    print(f"✅ Orden registrada. Total: Q{total}")

def listar():
    data = cargar()
    print("\n=== Órdenes de Venta ===")
    if not data:
        print("No hay registros.")
        return
    for o in data:
        print(f"{o['codigo']} - Cliente: {o['cliente']} - Total: Q{o['total']} - Estado: {o['estado']}")

def cambiar_estado():
    data = cargar()
    codigo = non_empty("Código de orden: ")
    orden = next((o for o in data if o["codigo"] == codigo), None)

    if not orden:
        print("⚠ No existe.")
        return

    print("Estados: Pendiente / En Proceso / Enviado / Entregado / Cancelado")
    nuevo = non_empty("Nuevo estado: ")

    # Si se envía o entrega, descontar inventario
    if orden["estado"] not in ["Enviado", "Entregado"] and nuevo in ["Enviado", "Entregado"]:
        for item in orden["items"]:
            inventario.sumar_producto(item["codigo"], -item["cantidad"])

    orden["estado"] = nuevo
    guardar(data)
    print("✅ Estado actualizado.")
