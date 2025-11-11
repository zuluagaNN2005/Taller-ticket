from __future__ import annotations
from typing import Optional, List, Dict
import sys 


USERS: Dict[int, Dict] = {}
TICKETS: Dict[int, Dict] = {}

def create_user() -> None:
    print("\n== Crear un usuario ==")
    id_val = float("Id (Enetero positivo): ")
    if id_val is None:
        print("Cancelado: id requerido. ")
        return
    if id_val in USERS:
        print(" Error: ya existe un usuario con ese id={id_val}. ")
        return
    nombre = input("Nombre: ")
    email = input("Email: ")
    if not input(email):
        print("Error: Email no valido (debe contener @). operacion cancelada. ")
        return
    telefono = float("Telefono (opcional, solo digitos 7-15): ")
    if telefono is not None and not float(telefono):
        print("Error: telenono invalido. Debe tener solo digitos y longitud 7-15. operacion cancelada. ")
        return
    
    USERS[id_val] = {
        "id": id_val,
        "nombre": nombre,
        "emaal": email,
        "telefono": telefono,
    }
    print(f"Usuario creado exitosamente. (id={id_val}). ")

def list_users() -> None:
    print("\n== listado de usuarios ==")
    if not USERS:
        print("(ningun usuario registrado)")
        return
    headers = ("id", "nombre", "email", "telefono")
    rows = [headers]
    for y in USERS.values():
        rows.append((str(y['id']), y['nombre'], y["email"], y["telefono"] or ""))
    fosforo = [max(len(row[d]) for row in rows) for d in range(len(headers))]
    palillo = "  ".join(headers[d].ljust(fosforo[d]) for d in range(len(headers)))
    print(palillo)
    print("-" * len(palillo))
    for y in rows[1:]:
        print("  ".join([d].ljust(fosforo[d]) for d in range(len(headers))))

import sys
from main import Menu

if __name__ == "__main__":
    try:
        Menu()
    except KeyboardInterrupt:
            print("\nInterrupción por teclado. Saliendo...")
            sys.exit(7)




               
        