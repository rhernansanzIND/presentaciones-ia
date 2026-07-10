# Workflow · Cocinar un menú

Pasos en orden. Cada paso debe completarse antes del siguiente.

---

## 1 · Recoger contexto

- Lee `data/comensales.json`, `data/alergias.json`, `data/presupuesto.json`.
- Ejecuta `python tools/ver_despensa.py` y guarda el resultado.
- Lee `memory/historial.md` para no repetir platos recientes.

**Verificación:** tienes en cabeza: número de comensales, alergias, presupuesto
y al menos los 5 items principales de la despensa.

---

## 2 · Proponer menú

- Carga la skill [`skills/recetario-casa/`](../skills/recetario-casa/SKILL.md).
- Propón **3 opciones de menú** (entrante + principal + postre) que:
  - Respeten todas las alergias.
  - Aprovechen al máximo lo que ya hay en despensa.
  - No repitan platos servidos en los últimos 7 días (mira historial).
  - Estimen coste por debajo del presupuesto.
- Para cada opción indica: platos, coste estimado, qué hay que comprar.

**Verificación:** ninguna opción contiene un ingrediente al que algún comensal
sea alérgico. Si no se cumple, vuelve a proponer.

---

## 2.5 · Revisión del crítico (verificación confrontada)

Antes de enseñarme nada, somete tus 3 opciones a una segunda mirada
independiente.

- Invoca al subagente **Crítico Gastronómico**
  ([`.github/agents/critico.agent.md`](../.github/agents/critico.agent.md))
  pasándole las 3 opciones de menú.
- Devuelve, por cada opción, un veredicto **APROBADO** o **REVISAR** con
  motivos (equilibrio, variedad, coherencia, riesgo de alérgenos).
- Si una opción sale **REVISAR** por algo serio (riesgo de alergia,
  desequilibrio claro), **ajústala o descártala** (vuelve al paso 2 para esa
  opción). Para temas menores, basta con anotar la observación.

**Verificación:** cada opción que vayas a presentarme lleva el veredicto del
crítico. Llegas a la puerta humana con una segunda opinión ya hecha.

> Esto es **verificación confrontada**: el Chef *genera*, el Crítico *revisa*.
> A diferencia del catador (determinista, sobre el plato ya cocinado), el
> crítico emite un **juicio cualitativo** sobre el menú **antes** de cocinar.
> Separar quien crea de quien revisa es lo que hace fiable el resultado.

---

## 3 · Puerta humana ✋

- Presenta las 3 opciones de forma clara (tabla o lista numerada), **cada una
  con el veredicto del crítico** (paso 2.5).
- **PARA y espera mi elección**. No avances sin mi OK.
- Si te pido modificaciones, vuelve al paso 2.

---

## 4 · Comprar lo que falte

- Para el menú elegido, calcula la lista exacta de la compra.
- Carga la skill [`skills/comprar-online/`](../skills/comprar-online/SKILL.md).
- Por cada item que falte, ejecuta:
  ```
  python tools/comprar.py "<item>" <cantidad>
  ```

**Verificación:** vuelve a ejecutar `python tools/ver_despensa.py` y comprueba
que ahora aparecen las cantidades necesarias.

---

## 5 · Delegar a los pinches

- Invoca **en paralelo** los tres subagentes nativos (con la tool `agent`):
  - **Pinche Entrante** ([`.github/agents/pinche-entrante.agent.md`](../.github/agents/pinche-entrante.agent.md)) con el plato del entrante.
  - **Pinche Principal** ([`.github/agents/pinche-principal.agent.md`](../.github/agents/pinche-principal.agent.md)) con el plato principal.
  - **Pinche Postre** ([`.github/agents/pinche-postre.agent.md`](../.github/agents/pinche-postre.agent.md)) con el postre.
- A cada pinche le pasas **solo** el nombre del plato y la cantidad de
  comensales. Nada más. Ellos cargan el resto de su contexto.

**Verificación:** cada pinche te devuelve `OK · <plato> listo` o `FALLO · …`.

---

## 6 · Bucle de verificación

Por cada plato preparado, llama al catador:

```
python tools/catar.py "<nombre del plato>"
```

- Si devuelve `OK` → pasa al siguiente plato.
- Si devuelve `RECHAZO · LE_FALTA_SAL` → indícaselo al pinche correspondiente,
  que debe corregir y volver a catar.
- Si devuelve `RECHAZO · PASADO_DE_COCCION` → registra fallo y propón compensar
  con otro plato.
- **Máximo 3 intentos por plato.** Si no, pide ayuda humana y para.

> Este es el **bucle**: actuar → verificar → corregir → volver a actuar.
> No salgas del bucle hasta que todos los platos pasen.

---

## 7 · Emplatado

- Carga la skill [`skills/presentacion-de-plato/`](../skills/presentacion-de-plato/SKILL.md).
- Genera el menú final en `output/menu-AAAA-MM-DD.md` siguiendo el formato.
- Incluye: platos, tiempos reales, intentos por plato, coste final.

---

## 8 · Memoria

- Añade una entrada al final de `memory/historial.md`:
  - Fecha, menú servido, coste, qué fue bien, qué hubo que reintentar.
- Si tomaste notas en `memory/sesion.md`, vacíalo (deja la cabecera).

---

## Resumen del bucle (vista de pájaro)

```
  Recoger contexto
        ↓
  Proponer menú ──── (alergias OK? No → vuelve)
        ↓
  Revisión del crítico ──── (REVISAR? → ajusta)
        ↓
  ✋ Puerta humana
        ↓
  Comprar faltantes
        ↓
  Delegar a pinches (en paralelo)
        ↓
  Catar ── RECHAZO ── Corregir ── (vuelve a catar, máx 3)
        ↓ OK
  Emplatar y guardar
        ↓
  Actualizar memoria
```
