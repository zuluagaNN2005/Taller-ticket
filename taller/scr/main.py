import sys
from main import Menu

if __name__ == "__main__":
    try:
        Menu()
    except KeyboardInterrupt:
            print("\nInterrupción por teclado. Saliendo...")
            sys.exit(0)


