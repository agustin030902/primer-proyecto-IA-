from player import Player
from board import HexBoard
import heapq

class SmartPlayer(Player):

    def play(self, board: HexBoard) -> tuple:
        moves = self.get_possible_moves(board)

        best_move = None
        best_score = float("-inf")

        opponent = 3 - self.player_id

        for move in moves:
            sim_board = board.clone()
            sim_board.place_piece(move[0], move[1], self.player_id)

            my_dist = self.shortest_path(sim_board, self.player_id)
            opp_dist = self.shortest_path(sim_board, opponent)

            score = opp_dist - my_dist

            if score > best_score:
                best_score = score
                best_move = move

        return best_move



    # Auxiliares
    def get_possible_moves(self, board):
        moves = []
        for r in range(board.size):
            for c in range(board.size):
                if board.board[r][c] == 0:
                    moves.append((r, c))
        return moves


    def shortest_path(self, board: HexBoard, player_id: int):

        size = board.size

        # Distancias
        dist = [[float("inf")] * size for _ in range(size)]
        pq = []

        # Inicialización según jugador
        if player_id == 1:
            # conecta izquierda a derecha
            for r in range(size):
                cost = self.cell_cost(board, r, 0, player_id)
                dist[r][0] = cost
                heapq.heappush(pq, (cost, r, 0))
        else:
            # conecta arriba hacia abajo
            for c in range(size):
                cost = self.cell_cost(board, 0, c, player_id)
                dist[0][c] = cost
                heapq.heappush(pq, (cost, 0, c))

        # Dijkstra
        while pq:
            current_cost, r, c = heapq.heappop(pq)

            if current_cost > dist[r][c]:
                continue

            # Si llegamos al borde objetivo
            if player_id == 1 and c == size - 1:
                return current_cost
            if player_id == 2 and r == size - 1:
                return current_cost

            for nr, nc in self.get_neighbors(r, c, size):
                cost = self.cell_cost(board, nr, nc, player_id)
                new_cost = current_cost + cost

                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))

        return float("inf")


    def cell_cost(self, board, r, c, player_id):
        if board.board[r][c] == player_id:
            return 0
        elif board.board[r][c] == 0:
            return 1
        else:
            return float("inf")


    def get_neighbors(self, r, c, size):
        # even-r layout
        if r % 2 == 0:
            directions = [(-1, 0), (-1, -1), (0, -1),
                          (0, 1), (1, 0), (1, -1)]
        else:
            directions = [(-1, 0), (-1, 1), (0, -1),
                          (0, 1), (1, 0), (1, 1)]

        neighbors = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < size and 0 <= nc < size:
                neighbors.append((nr, nc))

        return neighbors
