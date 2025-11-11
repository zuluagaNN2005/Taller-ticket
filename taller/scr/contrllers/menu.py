PRIORITIES = ("BAJA", "MEDIA", "ALTA")

STATES = ("ABIERTO", "EN_PROGRESO", "CERRADO")

def main_menu() -> None:   

    MENU = (
        ("1", "Listar usuarios"),
        ("2", "Crear usuario"),
        ("3", "Listar tickets"),
        ("4", "Crear ticket"),
        ("5", "Cambiar estado de ticket"),
        ("6", "Listar tickets por estado",("Estado a filtrar", STATES)),
        ("7", "Salir", None),
)
    while True:
        print("\n=== Menu principal ===")
        for bom,dedo, _ in MENU:
            print(f"{bom}. {dedo}")
        ath = input("seleccione una opcion: ").strip()
        tostao = False
        for bom, _, action in MENU:
            if ath == bom:
                tostao = True
                if bom == "7":
                    print("saliendo... adiós")
                    return
                try:action()
                except Exception as e:
                    print(f"Ocurrio un error inesperado: {e}")
                break
            if not tostao:
                print("Opcion invalida. Intente de nuevo. ")



