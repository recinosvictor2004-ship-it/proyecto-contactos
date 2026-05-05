# main.py
# Proyecto SCRUM - Sistema de Manufactura

import materias_primas
import proveedores
import productos
import clientes
import inventario
import reportes

def menu():
    while True:
        print("\n=== Sistema de Manufactura IAQ ===")
        print("1. Materias primas")
        print("2. Proveedores")
        print("3. Productos finales")
        print("4. Clientes")
        print("5. Inventario")
        print("6. Reportes")
        print("0. Salir")

        op = input("Opción: ").strip()

        if op == "1": materias_menu()
        elif op == "2": proveedores_menu()
        elif op == "3": productos_menu()
        elif op == "4": clientes_menu()
        elif op == "5": inventario.mostrar()
        elif op == "6": reportes.menu()
        elif op == "0":
            print("Saliendo...")
            break
        else:
            print("⚠ Opción inválida.")

def materias_menu():
    while True:
        print("\n=== Materias Primas ===")
        print("1. Registrar")
        print("2. Listar")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1": materias_primas.registrar()
        elif op == "2": materias_primas.listar()
        elif op == "0": break

def proveedores_menu():
    while True:
        print("\n=== Proveedores ===")
        print("1. Registrar")
        print("2. Listar")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1": proveedores.registrar()
        elif op == "2": proveedores.listar()
        elif op == "0": break

def productos_menu():
    while True:
        print("\n=== Productos Finales ===")
        print("1. Registrar")
        print("2. Listar")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1": productos.registrar()
        elif op == "2": productos.listar()
        elif op == "0": break

def clientes_menu():
    while True:
        print("\n=== Clientes ===")
        print("1. Registrar")
        print("2. Listar")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "1": clientes.registrar()
        elif op == "2": clientes.listar()
        elif op == "0": break

if __name__ == "__main__":
    menu()
