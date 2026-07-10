---
name: recetario-casa
description: Recetario de la casa. Úsalo SIEMPRE para proponer platos; no inventes recetas. Cada receta vive en recetas/ y declara tipo (entrante/principal/postre), ingredientes, tiempo y alérgenos.
---

# Recetario de la casa

## Cuándo usar

- Cuando el chef necesita **proponer platos** para un menú.
- Cuando un pinche necesita las **instrucciones detalladas** de un plato.

## Inventario

Cada plato es un fichero en `recetas/`:

| Fichero | Tipo | Personas | Tiempo | Alérgenos |
|---|---|---|---|---|
| `recetas/ensalada-cesar.md` | entrante | 4 | 15 min | lactosa, gluten, huevo |
| `recetas/crema-de-calabaza.md` | entrante | 4 | 25 min | lactosa |
| `recetas/tortilla-de-patatas.md` | principal | 4 | 45 min | huevo |
| `recetas/lubina-al-horno.md` | principal | 4 | 35 min | pescado |
| `recetas/arroz-con-leche.md` | postre | 4 | 30 min | lactosa |
| `recetas/flan-de-huevo.md` | postre | 4 | 60 min | huevo, lactosa |

## Cómo elegir un plato

1. Mira el **tipo** (entrante/principal/postre) que necesitas.
2. Filtra por **alérgenos** vs `data/alergias.json`. Si hay choque → fuera.
3. Filtra por **disponibilidad**: ¿están los ingredientes en despensa o son
   fáciles de comprar dentro del presupuesto?
4. Mira en `memory/historial.md` si lo has servido en los últimos 7 días.

## Convenciones de las recetas

- Los **gramajes son para 4 personas** (escala lineal si cambian).
- Las recetas marcan los pasos numerados.
- Los tiempos incluyen preparación y cocción.
- Cada receta termina con una sección "Verificable" que dice qué probar
  antes de dar por bueno el plato.

## Reglas

- **No inventes recetas.** Si lo que se pide no está en el inventario,
  propón una alternativa que sí lo esté.
- Si una receta tiene un alérgeno problemático, busca otra del mismo tipo.
- No mezcles dos recetas en una.
