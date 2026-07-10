---
name: comprar-online
description: Convenciones para generar la lista de la compra y registrar items en la despensa. Cárgala después de la puerta humana, antes de empezar a cocinar.
---

# Comprar online

## Cuándo usar

Después de que el menú esté aprobado, para conseguir los ingredientes que
faltan.

## Cómo calcular qué falta

Para cada ingrediente del menú:
```
falta = cantidad_necesaria - cantidad_en_despensa
si falta > 0 → comprar
```

## Cómo "comprar"

Por cada item, ejecuta:

```bash
python tools/comprar.py "<item>" <cantidad>
```

Ejemplos:
```bash
python tools/comprar.py "huevos" 6
python tools/comprar.py "nata" 200
python tools/comprar.py "canela" 1
```

> Esto añade el item a `data/despensa.json`. Es la simulación local de un
> "MCP de e-commerce".

## Formato de la lista para enseñar al humano

Antes de ejecutar las compras, muestra la lista en Markdown:

```markdown
**Lista de la compra:**
- [ ] huevos × 6 — 1,8 €
- [ ] nata × 200ml — 1,2 €
- [ ] canela × 1 — 0,5 €

**Total estimado: 3,5 €**
```

## Reglas

- **Redondea al alza** (mejor sobrar que faltar).
- **No compres lo que ya hay** en `data/despensa.json` en cantidad suficiente.
- Si el total **excede el presupuesto**, recorta del entrante antes que del
  principal o del postre.
- Después de comprar, vuelve a ejecutar `python tools/ver_despensa.py` para
  confirmar.
