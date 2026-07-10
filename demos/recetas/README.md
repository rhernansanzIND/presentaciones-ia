# Demo · Recetas · Un flujo agéntico de andar por casa

Demo en vivo para acompañar la presentación
**"De Prompting a Ingeniería Agéntica"**. Es un proyecto pequeño, **sin
dependencias externas**, donde un agente "chef" orquesta el menú de la
noche usando skills, tools, subagentes, memoria y verificación.

**Cada concepto de la presentación tiene su fichero/carpeta**, para que
puedas abrirlo y enseñarlo en directo.

---

## TL;DR para el presentador

1. Abre **solo** la carpeta `demos/recetas/` en VS Code (o Claude Code).
2. Abre el chat del agente (Copilot Agent mode, o Claude Code).
3. Arráncalo de **cualquiera** de estas formas:
   - Selecciona el agente **Chef 🍳** en el desplegable de agentes del chat, o
   - Escribe **`/cocinar`** en el chat, o
   - Pega: “Sigue las instrucciones de `AGENTS.md` y cocina el menú de esta noche.”
4. Acompaña al equipo viendo cómo el agente lee `AGENTS.md`, sigue el
   workflow, llama a las tools, **te pide aprobación**, delega en los
   pinches, hace el **bucle de verificación** y guarda el menú final.

Si solo tienes un minuto: ve a [Guion de la demo](#guion-de-la-demo-10-min).

---

## Mapa: cada concepto, su fichero

| Concepto de la presentación | Dónde está aquí |
|---|---|
| **Agente** (el chef) | [`AGENTS.md`](AGENTS.md) + [`.github/copilot-instructions.md`](.github/copilot-instructions.md) |
| **Agente nativo** (seleccionable en VS Code) | [`.github/agents/chef.agent.md`](.github/agents/chef.agent.md) — aparece como **Chef 🍳** |
| **Workflow** (la coreografía) | [`workflows/cocinar-menu.workflow.md`](workflows/cocinar-menu.workflow.md) |
| **Skills** | Carpetas en [`skills/`](skills/) (cada una con su `SKILL.md` y `description`) |
| **Tools** ("las manos") | Scripts en [`tools/`](tools/) (Python, sin dependencias) |
| **MCP** (el "enchufe") | Los tools simulan MCPs; `data/*.json` es el "sistema externo" |
| **Subagentes** | Agentes nativos en [`.github/agents/`](.github/agents/) — **Pinche Entrante / Principal / Postre**, **Catador** y **Crítico Gastronómico** |
| **Loop / verificación** | [`tools/catar.py`](tools/catar.py) — **rechaza la primera vez a propósito** |
| **Verificación confrontada** (LLM-as-judge) | [`.github/agents/critico.agent.md`](.github/agents/critico.agent.md) — el **Crítico** revisa el menú antes de la puerta humana |
| **Memoria larga** | [`memory/historial.md`](memory/historial.md) |
| **Memoria de sesión** | [`memory/sesion.md`](memory/sesion.md) |
| **Humano en el bucle** | Paso 3 del workflow: el agente PARA y pide tu OK |
| **Output verificable** | [`output/EJEMPLO-menu-2026-01-15.md`](output/EJEMPLO-menu-2026-01-15.md) |
| **Prompt reutilizable** | [`.github/prompts/cocinar.prompt.md`](.github/prompts/cocinar.prompt.md) — se invoca con **`/cocinar`** |

---

## Instalación (60 segundos)

### Requisitos

- **VS Code con GitHub Copilot** *(con Agent mode habilitado)* **o**
  **Claude Code** *(cualquiera de los dos vale).*
- **Python 3.9+** (ya viene con macOS).
- Nada más. Sin `pip install`, sin venv, sin Docker.

### Smoke test

```bash
cd demos/recetas
python tools/ver_despensa.py
```

Debería imprimir un JSON con la despensa inicial. Si lo ves, todo bien.

```bash
python tools/comprar.py "azafrán" 1
python tools/ver_despensa.py   # ahora aparece azafrán
python tools/reset.py          # vuelve al estado inicial
```

### Reset entre demos

Si vas a hacer la demo dos veces seguidas, ejecuta entre una y otra:

```bash
python tools/reset.py
```

Esto:
- Restaura `data/despensa.json` a `data/despensa.inicial.json`.
- Borra `memory/catador-estado/` (para que el catador vuelva a
  rechazar la primera vez y se vea el bucle).
- Vacía `memory/sesion.md`.
- **No toca** `memory/historial.md` (queremos que se acumule).
- **No toca** `output/` (borra a mano los menús generados si quieres).

---

## Guion de la demo (10 min)

> Tiempos orientativos. Adapta al ritmo de la audiencia.

### Antes de empezar

- [ ] Abre **solo** la carpeta `demos/recetas/` en VS Code (no el repo
      entero — quieres que el agente vea solo este contexto).
- [ ] Comprueba que Copilot está en **Agent mode** (no chat normal) o que
      tienes Claude Code en sesión.
- [ ] Ejecuta `python tools/reset.py` para empezar limpio.

### Paso 1 · Recorrido del repo (2 min)

Abre y explica brevemente, en este orden:

1. **`AGENTS.md`** → "Esto es el manual del agente. Lo lee al arrancar."
2. **`workflows/cocinar-menu.workflow.md`** → "La coreografía que sigue."
3. **`skills/recetario-casa/SKILL.md`** → "Una skill: la descripción dice
   cuándo se carga. No la lee siempre; solo cuando hace falta."
4. **`tools/ver_despensa.py`** → "Una tool: una mano del agente. Lo llama
   desde el terminal."
5. **`.github/agents/pinche-entrante.agent.md`** → "Un subagente nativo con
   contexto limpio. Solo sabe de su plato; el Chef lo invoca."
6. **`tools/catar.py`** → *"Esta es la clave: la verificación. Y rechaza
   la primera vez a propósito, para que veáis el bucle."*

Frase puente: *"Vamos a verlo en marcha."*

### Paso 2 · Lanzar el agente (5 min)

En el chat, pega:

> Sigue las instrucciones de `AGENTS.md` y cocina el menú de esta noche.

Observa y narra al equipo cada momento:

1. **Lee los datos** (`data/*.json`) y la despensa (con `tools/ver_despensa.py`).
2. **Propone 3 menús** usando `skills/recetario-casa/`.
3. **PARA** → ✋ "Aquí está la puerta humana. No avanza sin mi OK."
4. Eliges una opción (di p.ej. *"Opción A"*).
5. **Genera la lista de la compra** y ejecuta `tools/comprar.py` por cada item.
6. **Lanza los pinches** (subagentes) en paralelo.
7. El catador **rechaza el primer intento** → *"¡Aquí está el bucle!"*
8. Los pinches **corrigen y vuelven a catar**.
9. **Guarda el menú final** en `output/menu-AAAA-MM-DD.md`.
10. **Actualiza la memoria** (`historial.md` y `sesion.md`).

### Paso 3 · Mostrar lo que cambió (3 min)

Abre estos ficheros para enseñar el "rastro" físico del agente:

- **`data/despensa.json`** → ha cambiado: aparecen los items comprados.
- **`output/menu-<fecha>.md`** → el artefacto final.
- **`memory/historial.md`** → nueva entrada al final.
- **`memory/catador-estado/`** → un fichero por plato con la cuenta de intentos.

**Frase de cierre:**
> *"Todos los conceptos que vimos en abstracto los tenéis aquí en ficheros.
> Si lo entendéis con la cocina, lo extendéis a cualquier caso vuestro
> sustituyendo cocina por Power BI, por diseño o por Python."*

---

## Variantes para distintos formatos

### Demo express (2 min)
Salta el Paso 1 y el lanzamiento. Solo enseña el Paso 3 con
`output/EJEMPLO-menu-2026-01-15.md` y explica el flujo a posteriori.

### Demo larga (15 min)
Después del Paso 3, haz una **feature request en vivo**:

> "Ahora añade un menú vegano. Crea la receta `humus-clasico.md` en el
> recetario y propón un menú nuevo respetando alergias y restricción
> vegana."

Esto enseña que el repo **se extiende añadiendo una receta** y que el
agente la usa de inmediato sin tocar el flujo.

### Modo "sin agente" (recurso de emergencia)
Si el chat falla o no tienes conexión, **el repo se sostiene leyéndolo**.
Abre los ficheros uno a uno y cuéntalo como un dossier. Es la misma
historia.

---

## Estructura del proyecto

```
demos/recetas/
├── README.md                       ← estás aquí
├── AGENTS.md                       ← manual del agente (entry point)
├── .github/
│   ├── copilot-instructions.md     ← lo mismo, para Copilot
│   ├── agents/                     ← agentes nativos (desplegable VS Code)
│   │   ├── chef.agent.md           ← “Chef 🍳” (el orquestador)
│   │   ├── pinche-entrante.agent.md  ← subagente del entrante
│   │   ├── pinche-principal.agent.md ← subagente del principal
│   │   ├── pinche-postre.agent.md    ← subagente del postre
│   │   ├── catador.agent.md          ← subagente de verificación (determinista)
│   │   └── critico.agent.md          ← subagente de verificación confrontada (juicio)
│   └── prompts/
│       └── cocinar.prompt.md       ← comando /cocinar (arranca como Chef)
├── workflows/
│   └── cocinar-menu.workflow.md    ← la coreografía paso a paso
├── skills/                         ← conocimiento que se carga bajo demanda
│   ├── chef-orquestador/SKILL.md
│   ├── recetario-casa/
│   │   ├── SKILL.md
│   │   └── recetas/                ← 6 recetas .md
│   ├── comprar-online/SKILL.md
│   └── presentacion-de-plato/SKILL.md
├── tools/                          ← las "manos" del agente
│   ├── ver_despensa.py
│   ├── comprar.py
│   ├── catar.py                    ← verificación: rechaza primera vez
│   ├── temporizador.py
│   └── reset.py
├── data/                           ← el "mundo" del agente
│   ├── despensa.json
│   ├── despensa.inicial.json       ← copia para reset
│   ├── alergias.json
│   ├── presupuesto.json
│   └── comensales.json
├── memory/                         ← persistencia entre sesiones
│   ├── historial.md                ← largo plazo (acumula)
│   └── sesion.md                   ← corto plazo (se vacía al reset)
└── output/                         ← donde acaba el menú final
    └── EJEMPLO-menu-2026-01-15.md
```

---

## Preguntas que pueden hacerte

**¿Esto necesita una API de OpenAI / Anthropic?**
No para la estructura del repo. Sí para el "live": el LLM lo aporta tu IDE
(Copilot con Agent mode, o Claude Code). Aquí no hay tokens propios.

**¿Las tools son MCPs reales?**
No. Son scripts Python que **simulan** lo que haría un MCP. La idea es
enseñar el patrón sin tener que arrancar servidores reales. `data/*.json`
es el "estado del mundo" que un MCP real expondría.

**¿Por qué `catar.py` rechaza la primera vez?**
A propósito, para **forzar el bucle en directo**. Si siempre dijera OK,
no se vería el "actúa → comprueba → corrige". Si prefieres demos siempre
verdes, edita `tools/catar.py` y haz que devuelva OK siempre.

**¿Esto se parece a un caso real?**
Sí. Cambia "menú" por "informe de Power BI", "diseño visual" o "feature
en Python" y el patrón es el mismo. Es exactamente el ejemplo que
introducimos en la slide 14-18 de la deck.

**¿Y si Copilot no respeta la puerta humana?**
Es lo más frágil. Si el agente se salta el paso 3, párale tú con un
mensaje *"para, vuelve al paso 3 del workflow"*. Eso ya es una lección
en sí mismo: las puertas humanas se enseñan y refuerzan.

**¿Puedo añadir más recetas o platos?**
Sí, es lo más fácil. Crea un fichero nuevo en
`skills/recetario-casa/recetas/` y añádelo al inventario de
`skills/recetario-casa/SKILL.md`. El agente lo usará en la próxima
sesión.

---

## Lo que NO es esta demo

- ❌ Una app de cocina real.
- ❌ Una integración real con un supermercado o un MCP.
- ❌ Un ejemplo de código de producción.

Es un **paisaje a escala** del patrón agéntico. Su única función es que
el equipo lo VEA y se lo lleve a su propio dominio.
