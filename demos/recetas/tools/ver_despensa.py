#!/usr/bin/env python3
"""Tool · ver_despensa
Devuelve el contenido actual de la despensa en JSON.

Es la analogía local de un MCP que expone "qué hay en el inventario".

Uso:
    python tools/ver_despensa.py
"""
import json
import sys
from pathlib import Path

DESPENSA = Path(__file__).resolve().parent.parent / "data" / "despensa.json"


def main() -> int:
    if not DESPENSA.exists():
        print("[]")
        return 0
    with DESPENSA.open(encoding="utf-8") as f:
        data = json.load(f)
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
