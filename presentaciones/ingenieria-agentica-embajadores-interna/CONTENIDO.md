# Análisis de la charla original + adaptación a DATARET

## 1. Cómo están hechas las slides del original

La charla de tu compañero **no es HTML "a mano"**: está hecha con **[Slidev](https://sli.dev)**
(framework de presentaciones basado en Markdown + Vue) y *exportada* a una web estática.
Por eso al ver el código fuente aparecen clases `slidev-*`. La buena noticia: el **sistema de
diseño es CSS plano y muy replicable**, que es justo lo que hemos reproducido aquí en HTML puro.

### Sistema de diseño (lo que hemos copiado)

- **Paleta minimalista** (corporativa Indra): fondo casi blanco frío (`#f6f8f8`), texto petróleo (`#002532`),
  gris petróleo secundario (`#5d7178`) y un único acento fuerte: **turquesa Indra `#008a99`** (familia `#00b0bd`).
- **Tipografía**: `DM Sans` para texto/títulos, `JetBrains Mono` para detalles técnicos,
  `Fira Code` para código. Todo con tamaños **fluidos** (`clamp()`), así escala en cualquier pantalla.
- **Mucho aire**: slides centradas, ancho de contenido limitado (~900px), espaciadores generosos.

### Componentes reutilizables identificados

| Componente | Para qué |
|------------|----------|
| `slide--cover` | Portada y cierre |
| `slide--section` | Divisores de sección (numeral romano + título grande rojo, fondo opcional) |
| `slide--statement` | Frases de impacto a pantalla completa |
| `h2.underlined` | Título con subrayadito rojo |
| `diamond-rule` (◆) | Separador elegante entre bloques |
| `card` (barra roja a la izquierda) | El patrón más repetido: titular + explicación |
| `grid-2` / `grid-3` | Rejillas de tarjetas |
| `anatomy-stamp` + `chip` | Etiquetas tipo MEM/GOAL/SM (clave + valor) |
| `bullets` | Listas de puntos centradas |
| `author-badge` + `slide-counter` | Cromo fijo en las esquinas |
| Fragmentos (`v-click` → aquí `.fragment`) | Revelar contenido por pasos |

Además el original usa **diagramas SVG dibujados a mano** (líneas de tiempo, flujos) y
capturas de pantalla. Eso es lo más costoso de reproducir; para tu versión simplificada
puedes sustituirlos por una `card`, una imagen o un bloque de código.

## 2. El contenido del original (las 99 slides)

Es una charla técnica titulada **"Serious Agentic Engineering: Turning Tokens into Value"**.
Estructura en bloques (principios):

1. **Contexto**: la "era de la reimplementación", el código es casi gratis (8× output),
   de *vibe coding* a *ingeniería agéntica*.
2. **Principio I — No puedes alinear lo que no puedes verificar**: la técnica Ralph, el bucle
   (memoria/objetivo/máquina de estados), scratchpad, paralelización, orquestador, verificadores.
3. **La desalineación se acumula — detéctala pronto**: context poisoning, reward hacking,
   rollback + learnings, human-in-the-loop, reducción continua de deuda técnica.
4. **Los agentes escriben como leen**: RAG agéntico, búsqueda en vez de grep ciego.
5. **Las personas son el recurso escaso**: el output crece pero el tiempo de revisión no;
   triaje, code review más inteligente, artefactos interactivos, walkthroughs.
6. **La escala agéntica rompe la transferencia de conocimiento**: deuda cognitiva > deuda técnica,
   onboarding, formación continua.
7. **En la práctica**: preferencias de arquitectura (TDD, microservicios, aislamiento),
   trampas comunes, "no hagas FOMO, simplemente hazlo".

## 3. Cómo adaptarlo a DATARET

Tu objetivo es distinto al del original (que es una charla de divulgación): tú quieres
**presentar un plan a tu equipo**. Sugerencia de hilo conductor más corto y accionable:

| Bloque | Slide(s) sugeridas | Layout |
|--------|--------------------|--------|
| Portada | Título + subtítulo del plan | `slide--cover` |
| El porqué | 1 statement + 1 de contexto (volumen / revisión / conocimiento) | `slide--statement`, normal |
| Principio que adoptamos | "Verificar antes que alinear" como sección | `slide--section` |
| Cómo trabajamos | el bucle (memoria/objetivo/máquina de estados) + ejemplo de script | normal + código |
| Nuestros principios | aislamiento, menos contexto, TDD/microservicios | `grid-2` de cards |
| Riesgos y mitigaciones | trampas comunes adaptadas a clientes/proyectos DATARET | cards apiladas |
| Plan de acción | qué hacemos las próximas 4–8 semanas (talleres, pilotos) | `bullets` o `grid-3` |
| Cierre | Gracias + siguientes pasos | `slide--cover` |

### Ideas de adaptación concretas para DATARET (consultora IT)

- **Pilotos por proyecto**: elige 1 proyecto greenfield + 1 legacy de cliente; el aprendizaje difiere.
- **Talleres prácticos** sobre el código real del equipo, no slides (es el punto que más insiste el original).
- **Verificabilidad** encaja muy bien con el mundo consultoría: define métricas/criterios de aceptación
  por tarea antes de soltar al agente.
- **Aislamiento e interfaces como contrato**: alineado con microservicios/hexagonal, habitual en proyectos grandes.
- **Deuda cognitiva y onboarding**: clave en equipos con rotación; documentar el "porqué", no solo el "qué".
- **Formación**: trátalo como una nueva competencia (no una tarea más del backlog) y reserva tiempo y recursos.

> El esqueleto de `index.html` ya trae estas slides montadas como punto de partida.
> Sustituye los textos placeholder por los datos y ejemplos reales de tu equipo.
