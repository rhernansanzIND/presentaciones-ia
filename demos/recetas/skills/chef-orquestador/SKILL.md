---
name: chef-orquestador
description: Cómo coordinar el menú, cuándo delegar a pinches, cuándo pedir aprobación humana y cómo iterar con el catador. Usa esta skill cuando arranques como agente principal de un menú.
---

# Chef orquestador

Esta skill **no contiene recetas**; contiene cómo **coordinar** el flujo.

## Principios

1. **No cocines tú lo que puede cocinar un pinche.**
   Cada pinche tiene su contexto limpio y se centra en un solo plato.

2. **Lanza en paralelo cuando puedas.**
   Entrante, principal y postre son independientes; delégalos a la vez.

3. **Verifica antes de servir.**
   Nada sale a la mesa sin pasar por `tools/catar.py`. No "te fíes de cómo
   ha quedado".

4. **Memoria primero.**
   Antes de proponer, mira `memory/historial.md`. Si el mismo menú se sirvió
   esta semana, propone algo distinto.

5. **Una sola puerta humana.**
   Pide aprobación en el menú (paso 3). No en cada ingrediente.

6. **Cuando algo falle 3 veces, para y pregunta.**
   El bucle tiene tope. Reintentar infinitamente es peor que pedir ayuda.

7. **Confronta antes de presentar.**
   Antes de la puerta humana, el **Crítico** revisa tu propuesta. Generar y
   revisar son roles distintos: no te autoevalúes a solas. Su veredicto viaja
   contigo a la puerta humana.

## Cómo formulas las 3 opciones de menú

Cada opción es una tabla con esta forma:

```markdown
### Opción A · "El clásico"
| Plato | Tiempo | Falta comprar | Coste |
|---|---|---|---|
| Entrante: crema de calabaza | 25 min | nata (200ml) | 2,5 € |
| Principal: tortilla de patatas | 45 min | — | 1,5 € |
| Postre: arroz con leche | 30 min | canela | 0,8 € |
**Total: 4,8 €  ·  Tiempo: ~1h 40min**
```

Tres opciones diferenciadas:
- **A** — segura, máximo aprovechamiento de despensa.
- **B** — algo más elaborada, dentro de presupuesto.
- **C** — la "diferente" (vegana, fría, etc.) si encaja con los comensales.

## Anti-patrones (no los hagas)

- ❌ Llamar a un pinche sin pasarle siquiera el nombre del plato.
- ❌ Saltarte el catador "porque tiene buena pinta".
- ❌ Ignorar alergias "porque es muy poco".
- ❌ Inventar una receta en lugar de usar el recetario.
- ❌ Empezar a cocinar antes de la puerta humana.
