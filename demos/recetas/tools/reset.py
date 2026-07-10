#!/usr/bin/env python3
"""Tool · reset
Reinicia el estado entre demos. Útil para hacer la sesión varias veces
seguidas con el mismo punto de partida.

Lo que hace:
- Restaura `data/despensa.json` a la despensa inicial (la que está en
  `data/despensa.inicial.json`).
- Borra `memory/catador-estado/` (para que el catador vuelva a
  rechazar la primera vez).
- Vacía `memory/sesion.md` (deja la cabecera).
- NO toca `memory/historial.md` (queremos que se acumule).
- NO toca `output/` (puedes borrarlo a mano si quieres).

Uso:
    python tools/reset.py
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESPENSA = ROOT / "data" / "despensa.json"
DESPENSA_INI = ROOT / "data" / "despensa.inicial.json"
CATADOR_DIR = ROOT / "memory" / "catador-estado"
SESION = ROOT / "memory" / "sesion.md"


def main() -> int:
    pasos = []

    if DESPENSA_INI.exists():
        shutil.copyfile(DESPENSA_INI, DESPENSA)
        pasos.append(f"despensa restaurada desde {DESPENSA_INI.name}")
    else:
        pasos.append(f"AVISO: no existe {DESPENSA_INI.name}; despensa sin tocar")

    if CATADOR_DIR.exists():
        shutil.rmtree(CATADOR_DIR)
        pasos.append("catador-estado/ eliminado")
    else:
        pasos.append("catador-estado/ no existía")

    if SESION.exists():
        SESION.write_text(
            "# Sesión actual\n\n"
            "> Notas en curso del agente. Escribe aquí los aprendizajes que surjan.\n\n"
            "(vacío al iniciar)\n",
            encoding="utf-8",
        )
        pasos.append("memory/sesion.md vaciado")

    print("Reset completado:")
    for p in pasos:
        print(f"  · {p}")
    print("\nListo para una nueva demo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
