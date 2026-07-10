#!/usr/bin/env python3
"""Tool · catar (la verificación del agente)

El catador prueba un plato y devuelve un veredicto.

IMPORTANTE: es DETERMINISTA y guarda estado por plato. La primera vez que
cates un plato dirá "RECHAZO · LE_FALTA_SAL" → así el agente VE el bucle
en directo. La segunda vez dirá "OK".

Esto es a propósito: queremos que la demo enseñe la corrección, no solo
el éxito.

El estado se guarda en UN FICHERO POR PLATO dentro de
`memory/catador-estado/` (p. ej. `tortilla-de-patatas.json`). Así, catar
dos platos distintos a la vez nunca escribe en el mismo fichero y no hay
race conditions (cada plato tiene su propio estado aislado).

Códigos de salida:
    0 → OK (el plato pasa)
    1 → RECHAZO (hay que corregir y reintentar)
    2 → ERROR de uso

Uso:
    python tools/catar.py "<nombre del plato>"
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ESTADO_DIR = Path(__file__).resolve().parent.parent / "memory" / "catador-estado"


def slug(nombre: str) -> str:
    """Convierte el nombre de un plato en un nombre de fichero seguro y estable."""
    base = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode("ascii")
    base = re.sub(r"[^a-zA-Z0-9]+", "-", base).strip("-").lower()
    if not base:
        base = "plato-" + hashlib.sha1(nombre.encode("utf-8")).hexdigest()[:8]
    return base


def main() -> int:
    if len(sys.argv) != 2:
        print("ERROR: uso: python tools/catar.py \"<plato>\"", file=sys.stderr)
        return 2

    plato = sys.argv[1].strip()
    if not plato:
        print("ERROR: el nombre del plato no puede estar vacío", file=sys.stderr)
        return 2

    fichero = ESTADO_DIR / f"{slug(plato)}.json"

    if fichero.exists():
        with fichero.open(encoding="utf-8") as f:
            intentos = json.load(f).get("intentos", 0)
    else:
        intentos = 0

    intentos += 1

    ESTADO_DIR.mkdir(parents=True, exist_ok=True)
    with fichero.open("w", encoding="utf-8") as f:
        json.dump({"plato": plato, "intentos": intentos}, f, indent=2, ensure_ascii=False)
        f.write("\n")

    if intentos == 1:
        print(f"RECHAZO · {plato} · LE_FALTA_SAL")
        print("Motivo: el catador detecta que el plato está soso.")
        print("Acción esperada: añadir sal en el sitio que marca la receta y volver a catar.")
        return 1

    print(f"OK · {plato} · pasa el control de calidad (intento #{intentos})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
