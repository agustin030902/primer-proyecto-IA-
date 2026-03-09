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

`SmartPlayer` es un jugador heuristico de una jugada adelante (one-ply):

1. Genera todas las casillas vacias (`get_possible_moves`).
2. Para cada casilla, clona el tablero y simula su jugada.
3. Calcula una evaluacion de la posicion simulada.
4. Devuelve la jugada con mejor evaluacion.

### Como calcula el score

Para cada jugada simulada usa:

```text
score = opp_dist - my_dist
```

- `my_dist`: distancia minima para que `SmartPlayer` conecte sus lados.
- `opp_dist`: distancia minima para que el oponente conecte sus lados.

Interpretacion:

- Score grande => yo estoy mas cerca de ganar y/o el rival mas lejos.
- Score pequeno => mala jugada (no avanzo o dejo avanzar al rival).

### Como se obtienen `my_dist` y `opp_dist`

`shortest_path()` usa Dijkstra sobre el grafo hexagonal con vecindad `even-r`.

Costo por casilla (`cell_cost`):

- celda propia = costo `0`
- celda vacia = costo `1`
- celda rival = `infinito`

La distancia resultante representa cuantas celdas vacias faltan para completar una conexion.

- Jugador `1`: conecta izquierda -> derecha.
- Jugador `2`: conecta arriba -> abajo.

### Seleccion final de jugada

En `play()` se guarda la mejor jugada encontrada:

- `best_score` inicia en `-inf`.
- Si una jugada tiene score mayor, reemplaza a la actual.
- Al terminar el recorrido, retorna `best_move` como tupla `(fila, columna)`.

### Complejidad aproximada

Para un tablero `N x N`:

- hasta `N^2` jugadas candidatas.
- por cada jugada, 2 ejecuciones de Dijkstra.

Costo por turno aproximado:

```text
O(N^4 log N)
```
