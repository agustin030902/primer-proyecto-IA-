# Proyecto 1 IA - SmartPlayer para HEX

Este repositorio implementa un jugador autonomo de HEX en `solution.py`, alineado con la orientacion del proyecto:

- Hereda de `Player`.
- Implementa `play(board) -> tuple`.
- Decide la jugada por criterio de IA (heuristica de conexion).
- No usa lectura/escritura de archivos ni acceso a internet durante `play()`.

## Estrategia de IA implementada (solution.py)

La clase `SmartPlayer` usa una estrategia heuristica de una jugada adelante (one-ply):

1. Genera todas las jugadas legales (casillas vacias).
2. Simula cada jugada en una copia del tablero.
3. Evalua la posicion simulada con dos distancias:
   - Distancia minima de conexion propia.
   - Distancia minima de conexion del oponente.
4. Escoge la jugada con mayor valor de:

```text
score = opp_dist - my_dist
```

Interpretacion:

- Mientras menor sea `my_dist`, mas cerca estoy de conectar mis lados.
- Mientras mayor sea `opp_dist`, mas lejos queda el rival de su conexion.
- Maximizar `opp_dist - my_dist` balancea ataque y defensa en cada turno.

## Como se calcula la distancia de conexion

`shortest_path()` aplica Dijkstra sobre el grafo hexagonal (adyacencia `even-r layout`):

- Costo celda propia: `0`
- Costo celda vacia: `1`
- Costo celda rival: `infinito` (bloqueo)

Con esto, la distancia es el numero minimo de casillas vacias necesarias para completar una conexion entre los dos bordes objetivo:

- Jugador `1`: izquierda -> derecha.
- Jugador `2`: arriba -> abajo.

## Complejidad

Para un tablero `N x N`:

- Hay hasta `N^2` jugadas candidatas.
- Cada evaluacion ejecuta 2 veces Dijkstra en `N^2` nodos.

Complejidad aproximada por turno:

```text
O(N^4 log N)
```

Es una estrategia razonable para tamanos pequenos/medios y mantiene tiempos de decision controlados.

## Cumplimiento de requisitos del proyecto

- La logica de decision esta centralizada en `solution.py`.
- Se usa `from player import Player` y `from board import HexBoard`.
- El jugador es idempotente: no guarda estado global entre partidas.
- No depende de librerias externas (no requiere `requirements.txt`).

## Posibles mejoras (IA)

- Minimax con poda alpha-beta y heuristica de conexion.
- Monte Carlo Tree Search (MCTS) con rollout guiado.
- Heuristicas adicionales de puentes virtuales y control de centro.
