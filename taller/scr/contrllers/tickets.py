from typing import Dict, Optional

USERS: Dict[int, Dict] = {}
TICKETS: Dict[int, Dict] = {}


def create_ticket() -> None:
    print("\n== Crear un ticket ==")
    try:
        usuario_id = int(float("ID del usuario: "))
    except ValueError:
        print("Error: el ID del usuario debe ser un número entero.")
        return

    if usuario_id not in USERS:
        print(f"- Error: no existe usuario con id={usuario_id}.")
        return

    try:
        id_val = int(float("ID del ticket (entero positivo): "))
    except ValueError:
        print("Error: el ID del ticket debe ser un número entero.")
        return

    if id_val in TICKETS:
        print(f"- Error: ya existe un ticket con id={id_val}.")
        return

    titulo = input("Título: ").strip()
    if not titulo:
        print("Error: el título no puede estar vacío.")
        return

    descripcion = input("Descripción (opcional): ").strip()
    prioridad = input("Prioridad (BAJA, MEDIA, ALTA) [MEDIA]: ").upper() or "MEDIA"
    if prioridad not in ["BAJA", "MEDIA", "ALTA"]:
        print("Error: prioridad inválida.")
        return

    estado = input("Estado (ABIERTO, EN_PROGRESO, CERRADO) [ABIERTO]: ").upper() or "ABIERTO"
    if estado not in ["ABIERTO", "EN_PROGRESO", "CERRADO"]:
        print("Error: estado inválido.")
        return

    TICKETS[id_val] = {
        "id": id_val,
        "usuario_id": usuario_id,
        "titulo": titulo,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "estado": estado,
    }

    print(f"+ Ticket creado correctamente (id={id_val}).")

def list_tickets(filter_estado: Optional[str] = None) -> None:
    print("\n== Listado de tickets ==")
    tickets = list(TICKETS.values())

    if filter_estado:
        tickets = [t for t in tickets if t["estado"] == filter_estado]

    if not tickets:
        print("(ningún ticket para mostrar)")
        return

    print("id | usuario_id | prioridad | estado | título")
    print("-" * 60)
    for t in tickets:
        print(f"{t['id']} | {t['usuario_id']} | {t['prioridad']} | {t['estado']} | {t['titulo']}")

def change_ticket_state() -> None:
    print("\n== Cambiar estado de ticket ==")
    try:
        id_val = int(float("Id del ticket: "))
    except ValueError:
        print("Error: id inválido.")
        return

    if id_val not in TICKETS:
        print(f"- Error: no existe ticket con id={id_val}.")
        return

    current = TICKETS[id_val]['estado']
    print(f"Estado actual: {current}")

    nuevo = input("Nuevo estado (ABIERTO, EN_PROGRESO, CERRADO): ").upper()
    if nuevo not in ["ABIERTO", "EN_PROGRESO", "CERRADO"]:
        print("Error: estado inválido.")
        return

    if nuevo == current:
        print("(sin cambios — el estado es el mismo)")
        return

    TICKETS[id_val]['estado'] = nuevo
    print(f"+ Estado actualizado: ticket id={id_val} -> {nuevo}")
