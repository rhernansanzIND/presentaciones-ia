#!/usr/bin/env python3
"""Tool · comprar
Añade (o incrementa) un item en la despensa. Simula una llamada a un
servicio de compra online.

Uso:
    python tools/comprar.py "<item>" <cantidad>

Ejemplo:
    python tools/comprar.py "huevos" 6
"""
import json
import sys
from pathlib import Path

DESPENSA = Path(__file__).resolve().parent.parent / "data" / "despensa.json"


def main() -> int:
    if len(sys.argv) != 3:
        print("ERROR: uso: python tools/comprar.py \"<item>\" <cantidad>", file=sys.stderr)
        return 2

    item = sys.argv[1].strip().lower()
    try:
        cantidad = int(sys.argv[2])
    except ValueError:
        print("ERROR: cantidad debe ser un entero", file=sys.stderr)
        return 2

    if cantidad <= 0:
        print("ERROR: cantidad debe ser > 0", file=sys.stderr)
        return 2

    if DESPENSA.exists():
        with DESPENSA.open(encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    for entry in data:
        if entry["item"].lower() == item:
            entry["cantidad"] += cantidad
            break
    else:
        data.append({"item": item, "cantidad": cantidad})

    DESPENSA.parent.mkdir(parents=True, exist_ok=True)
    with DESPENSA.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"OK · añadido a despensa: {item} ×{cantidad}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
