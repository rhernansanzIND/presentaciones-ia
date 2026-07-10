# Guion para presentar · De Prompting a Ingeniería Agéntica · INTERNA

> **Versión interna**, para el equipo de **embajadores de IA**. El objetivo no es solo
> informar: es **motivar** y dejar al equipo con ganas de aplicarlo y contagiarlo.
> (Habrá luego una versión para todo el equipo, sin esta marca, que puede variar.)

Notas para quien presenta. No hace falta dominar el tema: con estas ideas puedes
defender cada slide. Tiempo objetivo: **25–30 min** + preguntas.
Avanza con `→`, retrocede con `←`, pulsa `f` para pantalla completa y `o` para ver todas.

> **Mini-glosario** (por si preguntan)
> - **Agente**: un modelo de IA que, en un bucle, usa herramientas y se corrige solo.
> - **Herramienta (tool)**: una acción que el agente puede ejecutar (leer un fichero, lanzar SQL, correr tests…).
> - **MCP**: un "enchufe" estándar para conectar el agente a tus sistemas (Snowflake, GitHub, navegador…).
> - **Skill**: una carpeta con un `SKILL.md` que guarda convenciones/procedimientos; el agente la usa solo cuando hace falta.
> - **Subagente**: un agente al que el principal delega una parte del trabajo.
> - **Verificable**: que se puede comprobar con una señal objetiva (un test, un dato). Si lo juzga otra IA, es *pseudo-verificable*.
> - **Verificación confrontada**: quien genera no se revisa a sí mismo; un agente *crítico* distinto juzga el resultado (LLM-as-judge) antes de la puerta humana.
> - **Spec-driven**: primero se escribe la especificación; de ahí salen el plan, las tareas y los tests.

---

## Apertura

**1. Portada.** Marca que es la **sesión interna para embajadores**. En una frase: "entender el salto de pedirle cosas a la IA, a diseñar procesos que se verifican solos, con nuestros casos reales".

**2. Statement.** La idea ancla del día: el trabajo ya no es teclear el prompt perfecto, sino diseñar el bucle. Deja que cale 3 segundos.

**3. Objetivo de hoy.** Cuatro puntos (0 al 3). Recalca: "no necesitáis ser expertos; como embajadores, vuestro papel es entenderlo y contagiarlo".

## Antes de empezar · Conceptos básicos

**4. Sección.** "Nivelamos vocabulario en 3 minutos para que nadie se pierda."

**5. Glosario 1.** LLM (cerebro), prompt (encargo), contexto (lo que cabe en la mesa), agente (trabajador autónomo), herramienta (las manos). Lee la tabla rápido; la analogía es lo que se queda.

**6. Glosario 2.** MCP (enchufe universal), skill (manual de la casa), loop (probar y rectificar), workflow (receta escrita), subagente (ayudante), verificación (probar el plato). No te detengas mucho: se reforzará con el ejemplo.

**7. Cómo encajan.** El diagrama clave del bloque: un **agente** es un LLM + herramientas + skills girando en un **bucle** hasta que la **verificación** da OK; tú lo orquestas en un **workflow**. "No son conceptos sueltos."

## Parte I · Dos formas de trabajar con IA

**8. Sección.** Transición. "Empecemos por la diferencia."

**9. Prompting básico.** Es lo que casi todos hacen hoy: un chat. Pregunta → respuesta → copio/pego. Señala el diagrama: *no toca nada por sí mismo*.

**10. Dónde se rompe.** Aquí está el "por qué nos importa". No ejecuta, no se corrige, pierde el hilo, no escala. Sirve para borradores, no para entregar un caso completo.

**11. Ingeniería agéntica.** El salto. Tres verbos: **actúa, itera, se verifica**. Ejemplo rápido: "en vez de pegarte un SQL, lo ejecuta, ve el error y lo arregla".

**12. Comparativa.** Recorre las dos columnas. Frase para cerrar: "no es mejor IA, es otra forma de usarla: como un proceso, no como un chat".

**13. Statement.** El cambio mental: tú defines el *qué* y *cómo se valida*; el agente hace el *cómo*. Tu valor se mueve a diseñar y supervisar.

## Un ejemplo de andar por casa · Cocinar un menú

> El hilo conductor: una **receta de cocina**. Sirve para fijar todos los conceptos antes de la anatomía técnica. Cuéntalo con humor, es el momento más cercano.

**14. Sección.** "Dejemos el código un momento. Vamos a cocinar."

**15. El encargo.** La tarea (un menú de 3 platos) tiene 6 pasos. Léelos: decidir menú, mirar despensa/comprar, preparar, cocinar con tiempos, probar y rectificar, emplatar. "Veamos esto de dos formas."

**16. Opción A · Vibe coding.** Un único prompt: "hazme un menú y cocínalo". Sale algo que suena bien, pero no ha mirado la despensa, no ha probado el plato, no se corrige. Te lo comes **a ciegas**. Rápido de pedir, imposible de confiar.

**17. Opción B · Agéntico.** El mismo menú como **flujo**: un agente "chef" mira la despensa (MCP), cocina con el recetario (skill), delega entrante/postre (subagentes), **prueba de sal** (verificación) y solo emplata si pasa el OK; si está soso, vuelve a sazonar (bucle). Apóyate en el diagrama. Remata con la nota de abajo: además del **catador** (prueba el plato, determinista) hay un **crítico** que juzga el menú con criterio — *quien cocina no se evalúa a sí mismo*. Es la verificación confrontada que se ve en la demo.

**18. Cada concepto en la cocina.** La tabla que cierra el ejemplo: chef=agente, recetario=skill, despensa=MCP, robot de cocina=plugins/herramientas, probar de sal=loop+verificación, crítico=verificación confrontada (LLM-as-judge), pinches=subagentes. Hay **dos verificaciones**: el catador es objetivo (un test); el crítico es un juicio de otro agente. Y la columna de la derecha lo lleva a vuestro trabajo. Frase: "orquestar y verificar, en vez de pedir y rezar".

## Parte II · Anatomía de un flujo agéntico

**19. Sección.** "Buenas noticias: son pocas piezas y siempre las mismas."

**20. El bucle.** La slide más importante. Memoria + objetivo + pasos. Apóyate en el diagrama: actúa → resultado → ¿cumple objetivo? → si no, vuelve (con memoria); si sí, termina. Los tres "chips" de abajo resumen las piezas.

**21. Verificable.** Insiste: **si no sabes cómo verificarlo, ese es el primer problema**, no el prompt. Verificable = test/dato; pseudo-verificable = otra IA juzga (útil para "diseño bonito" o "texto correcto"). Matiz clave (lo refuerza la última viñeta): el juez debe ser **otro agente, no el que genera** — eso es verificación confrontada, y en la demo es el rol del Crítico.

**22. Herramientas y MCP.** El modelo solo habla; las herramientas le dan manos. MCP = el estándar para enchufarlo a Snowflake, GitHub, el navegador. Mismo conector para cualquier agente.

**23. Skills.** *Vuestra palanca principal.* Una carpeta con instrucciones (vuestras convenciones). La **descripción** dice cuándo usarla; se carga **solo cuando hace falta**; vive en el repo (conocimiento de equipo, no de una persona). El ejemplo de la izquierda es real para el Caso 1.

**24. Subagentes.** Delegar para paralelizar, especializar (un "revisor") y aislar. Regla de oro: **menos contexto = mejor trabajo**.

**25. Humano en el bucle.** Autónomo ≠ sin control. Las ✋ son puntos de aprobación: apruebas spec y plan (barato), no cada línea (caro).

**26. La caja de herramientas.** Aterrízalo: "todo esto ya lo tenéis en VS Code + Copilot / Claude Code". Instructions, prompts, skills, agentes, MCP, subagentes.

## Parte III · Vuestros casos

> Patrón para los tres: primero la slide de **flujo** (el dibujo), luego la de **piezas** (la tabla). Cuenta la historia con el diagrama y usa la tabla para el "cómo".

**27. Sección.** "Vamos a vuestros tres casos."

**28–29. Caso 1 · Power BI sobre Snowflake.**
- Idea: el agente perfila las tablas de Snowflake, propone el modelo en estrella, genera el informe como **texto** (formato TMDL/PBIP, versionable) y lo **valida solo**.
- Verificación fuerte: Best Practice Analyzer sin errores + los totales en DAX cuadran con un **control SQL**. Si no cuadran, regenera.
- Puerta humana: aprobar el modelo antes de los visuales.
- Si preguntan "¿esto existe?": sí, Power BI guarda el proyecto como texto y Snowflake tiene conector MCP.

**30–31. Caso 2 · Diseño desde una imagen.**
- La clave es el **bucle visual cerrado**: genera UI → renderiza en el navegador → **hace una captura** → la **compara** con la imagen → ajusta. Repite hasta parecerse.
- La comparación la hace un modelo de visión (pseudo-verificable). Además, checks objetivos: accesibilidad y que compile.
- Sin la skill de **design system**, inventa estilos. Con ella, reutiliza vuestros componentes.

**32–33. Caso 3 · Spec-driven en Python.**
- El más "de manual". Spec → Plan → Tareas → Implementar (test→código) → Verificar.
- Lo potente: los **criterios de la spec se convierten en tests**. Verificación 100% objetiva (pytest/ruff/mypy en verde).
- Fases en la slide 33. Aísla cada funcionalidad en su rama/worktree.

**34. Patrón común.** Remata: los tres son el mismo bucle; solo cambian las piezas. "Aprended uno y sabréis montar el resto."

## Parte IV · Cómo empezar

**35. Sección.** "¿Y mañana qué hago?"

**36. Buenas prácticas.** Las cuatro. La primera es la más importante: empezar por la verificación.

**37. Errores comunes.** Son las objeciones que vais a oír. Tenlas preparadas; cada una con su solución.

**38. Plan de adopción.** Gatear (1 caso, 1 equipo) → andar (repetible) → correr (escalar). Mensaje: un proyecto nuevo *y* uno existente.

**39. Statement.** "No FOMO. Pequeño y verificable." El patrón se aprende practicando.

**40. Próximos pasos.** Concreto y accionable: elegir caso, definir verificación, primera skill, taller. Aquí pides compromiso.

## Parte V · IA Context

**41. Sección.** Transición a lo nuestro: "¿cómo encaja todo esto con IA Context?".

**42. IA Context · qué es y cómo encaja.** La capa que convierte la IA de un setup personal en una capacidad de equipo repetible (CLI + consola web). Empaqueta y versiona las piezas que ya vimos —rules, skills, prompts, agents, MCP y tools— con `.aicontext/manifest.yaml` como única fuente de verdad. Aporta: contexto orientado a producto, onboarding rápido, entrega consistente y multi-asistente.

**42b. IA Context · cómo funciona.** Los cuatro mecanismos: (1) una fuente de verdad en el manifest, (2) versionado en la rama `aicontext`, (3) multi-asistente (Copilot, Claude Code, OpenCode) generado desde `.aicontext/`, (4) workspaces enfocados que cargan solo los repos y contexto necesarios. Idea clave: la IA sigue al producto, no a los límites del repo.

**43. Cierre.** Pregunta abierta para arrancar el debate: "¿qué caso pilotamos primero?".

---

### Si solo tienes 10 minutos
Slides **2 → 7 → 11 → 17 → 18 → 20 → 21 → (un caso) → 39 → 40**.

> Para embajadores: no te saltes el **ejemplo de la receta (14–18)**; es el que mejor se recuerda y el que pueden reutilizar para explicárselo a otros.

### Preguntas que pueden hacerte
- *"¿Esto reemplaza a los desarrolladores?"* No: mueve el trabajo a diseñar el flujo, definir la verificación y supervisar. El criterio humano sigue siendo el cuello de botella.
- *"¿Y la seguridad / datos?"* Las herramientas y MCP se configuran con permisos. Empieza en entornos de prueba y con puertas humanas.
- *"¿Por dónde empiezo sin romper nada?"* Un caso pequeño, en una rama aislada, con verificación clara.
