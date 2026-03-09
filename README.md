# Proyecto 1 IA - SmartPlayer para HEX

## Estructura de entrega segun PDF

La orientacion indica esta estructura minima:

```text
Nombre_Apellido1_Apellido2/
├── solution.py        # Obligatorio
├── requirements.txt   # Opcional (solo si hay librerias externas)
└── README.md          # Opcional junto a estrategia.pdf (debe existir al menos uno)
```

En esta entrega:

- `solution.py`: implementa `SmartPlayer`.
- `README.md`: describe la estrategia usada.
- `requirements.txt`: no aplica (no se usan librerias externas).

## Resumen tecnico de solution.py

`SmartPlayer` evalua todas las jugadas legales y elige la que maximiza:

```text
score = opp_dist - my_dist
```

donde `my_dist` y `opp_dist` se calculan con Dijkstra sobre el tablero hex (even-r):

- celda propia = costo `0`
- celda vacia = costo `1`
- celda rival = `infinito`

Esto prioriza avanzar su propia conexion y bloquear la del oponente en cada turno.
