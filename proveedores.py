# proveedores.py
# Sprint 2 - Proveedores

from persistence import load_json, save_json
from validators import non_empty, email, phone, unique_code

FILE = "proveedores.json"

def cargar():
    return load_json(FILE, [])

def guardar(data):
    save_json(FILE, data)

def registrar():
    data = cargar()
    print("\n=== Registrar Proveedor ===")

    while True:
        codigo = non_empty("Código: ")
        if unique_code(codigo, data, "codigo"):
            break
        print("⚠ Código repetido.")

    empresa = non_empty("Empresa: ")
    contacto = non_empty("Contacto: ")
    direccion = non_empty("Dirección: ")
    tel_cel = phone("Teléfono celular: ")
    tel_fijo = phone("Teléfono fijo: ")
    correo = email("Correo: ")

    item = {
        "codigo": codigo,
        "empresa": empresa,
        "contacto": contacto,
        "direccion": direccion,
        "tel_cel": tel_cel,
        "tel_fijo": tel_fijo,
        "correo": correo,
        "historial_transacciones": []
    }

    data.append(item)
    guardar(data)
    print("✅ Registrado.")

def listar():
    data = cargar()
    print("\n=== Proveedores ===")
    if not data:
        print("No hay registros.")
        return
    for p in data:
        print(f"\n  Código    : {p['codigo']}")
        print(f"  Empresa   : {p['empresa']}")
        print(f"  Contacto  : {p['contacto']}")
        print(f"  Dirección : {p['direccion']}")
        print(f"  Celular   : {p['tel_cel']}")
        print(f"  Fijo      : {p['tel_fijo']}")
        print(f"  Correo    : {p['correo']}")
        historial = p.get("historial_transacciones", [])
        print(f"  Historial : {len(historial)} transacción(es)")

def editar():
    data = cargar()
    codigo = non_empty("Código a editar: ")
    item = next((p for p in data if p["codigo"] == codigo), None)
    if not item:
        print("⚠ No encontrado.")
        return

    print(f"\nEditando '{item['empresa']}' — Enter para mantener valor actual:")
    v = input(f"  Empresa [{item['empresa']}]: ").strip()
    if v: item["empresa"] = v
    v = input(f"  Contacto [{item['contacto']}]: ").strip()
    if v: item["contacto"] = v
    v = input(f"  Dirección [{item['direccion']}]: ").strip()
    if v: item["direccion"] = v
    v = input(f"  Celular [{item['tel_cel']}]: ").strip()
    if v: item["tel_cel"] = v
    v = input(f"  Fijo [{item['tel_fijo']}]: ").strip()
    if v: item["tel_fijo"] = v
    v = input(f"  Correo [{item['correo']}]: ").strip()
    if v: item["correo"] = v

    guardar(data)
    print("✅ Actualizado.")

def eliminar():
    data = cargar()
    codigo = non_empty("Código a eliminar: ")
    item = next((p for p in data if p["codigo"] == codigo), None)
    if not item:
        print("⚠ No encontrado.")
        return
    confirmar = input(f"¿Eliminar '{item['empresa']}'? (s/n): ").strip().lower()
    if confirmar == "s":
        data.remove(item)
        guardar(data)
        print("✅ Eliminado.")
    else:
        print("Cancelado.")
