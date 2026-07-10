#!/usr/bin/env python3
"""Tool · temporizador
Registra una cuenta de tiempo para un plato. No espera realmente, solo
imprime el registro (útil para que el agente narre los tiempos sin
bloquear la demo).

Uso:
    python tools/temporizador.py <minutos> "<plato>"
"""
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print("ERROR: uso: python tools/temporizador.py <minutos> \"<plato>\"", file=sys.stderr)
        return 2

    try:
        minutos = int(sys.argv[1])
    except ValueError:
        print("ERROR: minutos debe ser entero", file=sys.stderr)
        return 2

    if minutos <= 0:
        print("ERROR: minutos debe ser > 0", file=sys.stderr)
        return 2

    plato = sys.argv[2].strip()
    print(f"⏱  Temporizador registrado: {minutos} min para '{plato}' · OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
