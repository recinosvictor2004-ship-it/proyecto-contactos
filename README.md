# Sistema de Gestión de Manufactura — IAQ

Sistema de gestión integral para empresas de manufactura, desarrollado en Python con el marco de trabajo SCRUM.

---

## Cómo ejecutar

```bash
python main.py
```

---

## Módulos del sistema

| Archivo | Descripción |
|---|---|
| `main.py` | Menú principal y navegación |
| `materias_primas.py` | Gestión de materias primas |
| `proveedores.py` | Gestión de proveedores |
| `productos.py` | Gestión de productos finales |
| `clientes.py` | Gestión de clientes |
| `produccion.py` | Órdenes de producción |
| `ventas.py` | Órdenes de venta |
| `inventario.py` | Control de inventario |
| `reportes.py` | Generación de reportes |
| `persistence.py` | Persistencia de datos en JSON |
| `validators.py` | Validaciones de entrada |

---

## Funcionalidades

### Materias Primas
- Registrar, listar, editar y eliminar materias primas
- Campos: código, nombre, descripción, proveedor, stock, precio/unidad, fecha de adquisición, fecha de vencimiento
- El inventario se actualiza automáticamente al registrar

### Proveedores
- Registrar, listar, editar y eliminar proveedores
- Campos: código, empresa, contacto, dirección, teléfonos, correo, historial de transacciones

### Productos Finales
- Registrar, listar, editar y eliminar productos finales
- Campos: código, nombre, descripción, precio de venta, stock, fecha de fabricación, fecha de vencimiento
- El inventario se actualiza automáticamente al registrar

### Clientes
- Registrar, listar, editar y eliminar clientes
- Campos: código, empresa, contacto, dirección, teléfonos, correo, historial de transacciones
- El historial se actualiza automáticamente al crear una orden de venta

### Producción
- Crear y listar órdenes de producción
- Cambiar estado: `Pendiente → En Proceso → Completada / Cancelada`
- Al completar: descuenta materias primas del inventario y suma el producto fabricado
- Valida stock suficiente antes de completar

### Ventas
- Crear y listar órdenes de venta
- Cambiar estado: `Pendiente → En Proceso → Enviado → Entregado / Cancelado`
- Al pasar a Enviado/Entregado: descuenta productos del inventario
- Valida stock suficiente antes de procesar

### Inventario
- Vista general de stock de materias primas y productos finales
- Se actualiza automáticamente con cada registro, producción y venta

### Reportes
1. Materias primas en stock
2. Proveedores con historial de transacciones
3. Órdenes de producción y su estado
4. Productos finales en stock
5. Clientes con historial de transacciones
6. Órdenes de venta y su estado
7. Inventario general

---

## Persistencia de datos

Los datos se guardan automáticamente en archivos JSON en la misma carpeta:

| Archivo | Contenido |
|---|---|
| `materias_primas.json` | Registro de materias primas |
| `proveedores.json` | Registro de proveedores |
| `productos.json` | Registro de productos finales |
| `clientes.json` | Registro de clientes |
| `produccion.json` | Órdenes de producción |
| `ventas.json` | Órdenes de venta |
| `inventario.json` | Stock actual |

---

## Validaciones

- Códigos únicos por entidad (no se permiten duplicados)
- Campos de texto no pueden estar vacíos
- Stock y cantidades deben ser enteros positivos
- Precios deben ser números mayores o iguales a cero
- Fechas en formato `dd/mm/aaaa`
- Teléfonos solo dígitos, mínimo 7 caracteres
- Correos deben contener `@` y dominio válido

---

## Sprints SCRUM

| Sprint | Módulos desarrollados |
|---|---|
| Sprint 1 | `persistence.py`, `validators.py` — Infraestructura base |
| Sprint 2 | `materias_primas.py`, `proveedores.py` |
| Sprint 3 | `productos.py`, `clientes.py` |
| Sprint 4 | `produccion.py`, `inventario.py` |
| Sprint 5 | `ventas.py`, `reportes.py`, `main.py` |

---

## Integrantes del equipo

| Rol SCRUM | Nombre |
|---|---|
| Product Owner | |
| Scrum Master | |
| Developer | |
| Developer | |
| Developer | |
