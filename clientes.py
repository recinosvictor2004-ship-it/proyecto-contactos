# clientes.py
# Sprint 3 - Clientes

from persistence import load_json, save_json
from validators import non_empty, email, phone, unique_code

FILE = "clientes.json"

def cargar():
    return load_json(FILE, [])

def guardar(data):
    save_json(FILE, data)

def registrar():
    data = cargar()
    print("\n=== Registrar Cliente ===")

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
    print("\n=== Clientes ===")
    if not data:
        print("No hay registros.")
        return
    for c in data:
        print(f"\n  Código    : {c['codigo']}")
        print(f"  Empresa   : {c['empresa']}")
        print(f"  Contacto  : {c['contacto']}")
        print(f"  Dirección : {c['direccion']}")
        print(f"  Celular   : {c['tel_cel']}")
        print(f"  Fijo      : {c['tel_fijo']}")
        print(f"  Correo    : {c['correo']}")
        historial = c.get("historial_transacciones", [])
        print(f"  Historial : {len(historial)} transacción(es)")

def editar():
    data = cargar()
    codigo = non_empty("Código a editar: ")
    item = next((c for c in data if c["codigo"] == codigo), None)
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
    item = next((c for c in data if c["codigo"] == codigo), None)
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

def agregar_historial(codigo_cliente, entrada):
    data = cargar()
    cliente = next((c for c in data if c["codigo"] == codigo_cliente), None)
    if cliente:
        cliente.setdefault("historial_transacciones", []).append(entrada)
        guardar(data)
