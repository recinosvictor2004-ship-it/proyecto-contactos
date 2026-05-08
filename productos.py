# productos.py
# Sprint 3 - Productos Finales

from persistence import load_json, save_json
from validators import non_empty, non_negative_float, positive_int, unique_code, date
import inventario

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
    fecha_fabricacion = date("Fecha de fabricación (dd/mm/aaaa): ")
    fecha_vencimiento = date("Fecha de vencimiento (dd/mm/aaaa, Enter para omitir): ", optional=True)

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
    inventario.sumar_producto(codigo, stock)
    print("✅ Registrado.")

def listar():
    data = cargar()
    print("\n=== Productos Finales ===")
    if not data:
        print("No hay registros.")
        return
    for p in data:
        print(f"\n  Código       : {p['codigo']}")
        print(f"  Nombre       : {p['nombre']}")
        print(f"  Descripción  : {p['descripcion']}")
        print(f"  Precio venta : Q{p['precio']}")
        print(f"  Stock        : {p['stock']}")
        print(f"  Fabricación  : {p.get('fecha_fabricacion', '-')}")
        print(f"  Vencimiento  : {p.get('fecha_vencimiento') or 'N/A'}")

def editar():
    data = cargar()
    codigo = non_empty("Código a editar: ")
    item = next((p for p in data if p["codigo"] == codigo), None)
    if not item:
        print("⚠ No encontrado.")
        return

    print(f"\nEditando '{item['nombre']}' — Enter para mantener valor actual:")
    v = input(f"  Nombre [{item['nombre']}]: ").strip()
    if v: item["nombre"] = v
    v = input(f"  Descripción [{item['descripcion']}]: ").strip()
    if v: item["descripcion"] = v
    v = input(f"  Precio [{item['precio']}]: ").strip()
    if v:
        try:
            f = float(v)
            if f >= 0: item["precio"] = f
        except: pass
    v = input(f"  Stock [{item['stock']}]: ").strip()
    if v and v.isdigit() and int(v) > 0: item["stock"] = int(v)
    v = input(f"  Fecha fabricación [{item.get('fecha_fabricacion','')}]: ").strip()
    if v: item["fecha_fabricacion"] = v
    v = input(f"  Fecha vencimiento [{item.get('fecha_vencimiento','')}]: ").strip()
    if v: item["fecha_vencimiento"] = v or None

    guardar(data)
    print("✅ Actualizado.")

def eliminar():
    data = cargar()
    codigo = non_empty("Código a eliminar: ")
    item = next((p for p in data if p["codigo"] == codigo), None)
    if not item:
        print("⚠ No encontrado.")
        return
    confirmar = input(f"¿Eliminar '{item['nombre']}'? (s/n): ").strip().lower()
    if confirmar == "s":
        data.remove(item)
        guardar(data)
        print("✅ Eliminado.")
    else:
        print("Cancelado.")
