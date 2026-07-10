---
name: presentacion-de-plato
description: Formato del menú final emplatado. Cárgala al guardar el output al terminar el bucle de cocina.
---

# Presentación de plato

## Cuándo usar

Al terminar de cocinar y catar, para guardar el menú final.

## Formato del output

Guarda el fichero en `output/menu-AAAA-MM-DD.md` (sustituye por la fecha de hoy).

Plantilla exacta:

```markdown
# Menú del [día] de [mes] de [año]

> Para X personas · Presupuesto: usado Y € de Z € disponibles · Ocasión: …

## 🥗 Entrante · [Nombre del plato]
- **Tiempo real:** X min
- **Intentos del catador:** N (motivo si rechazó)
- **Notas:** …

## 🍽 Principal · [Nombre del plato]
- **Tiempo real:** X min
- **Intentos del catador:** N (motivo si rechazó)
- **Notas:** …

## 🍰 Postre · [Nombre del plato]
- **Tiempo real:** X min
- **Intentos del catador:** N (motivo si rechazó)
- **Notas:** …

---

**Total estimado:** X €  ·  **Tiempo total:** Y min

### Pinches involucrados
- Pinche-entrante: ✓
- Pinche-principal: ✓ (Z intentos)
- Pinche-postre: ✓

### Aprendizajes para `memory/historial.md`
- …
```

## Reglas

- Sustituye **todos** los placeholders entre corchetes.
- Si un plato rechazó, deja constancia del motivo (es información valiosa
  para próximas sesiones).
- Mira `output/EJEMPLO-menu-2026-01-15.md` como referencia visual.
