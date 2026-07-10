# Plan IA · DATARET

Repo unificado del Plan IA. Dos bloques:

```
plan_ia_minsait/
├── presentaciones/   ← decks HTML para sesiones internas
└── demos/            ← repos de ejemplo para enseñar conceptos en vivo
```

## `presentaciones/`

Decks HTML simples, sin build, con un sistema de diseño común.

- Abrir [presentaciones/index.html](presentaciones/index.html) en el navegador → índice de todas.
- Las decks viven en carpetas hermanas (p.ej. `presentaciones/ingenieria-agentica-embajadores-interna/`).
- El CSS, el JS y las imágenes comunes están en `presentaciones/shared/`.
- Para crear una deck nueva: copiar `presentaciones/_plantilla/` y enlazarla desde `presentaciones/index.html`.

## `demos/`

Proyectos pequeños y autocontenidos que **ejemplifican en vivo** lo que se cuenta en los decks.
Pensados para abrirlos en VS Code o Claude Code durante la sesión y enseñar el patrón con código real.

| Demo | Acompaña a | Qué muestra |
|---|---|---|
| [demos/recetas/](demos/recetas/) | "De Prompting a Ingeniería Agéntica" — ejemplo de la receta | Agente, subagentes, skills, tools, loop, verificación, memoria, puerta humana |

Cada demo tiene su propio `README.md` con instalación y guion paso a paso.

---

## Sistema de diseño de las decks (cheatsheet)

### Personalizar colores

Edita las variables al principio de `presentaciones/shared/css/deck.css`:

```css
:root {
  --crimson: #d40000;
}
```
