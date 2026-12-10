from .Rule1 import (
    BoardSetup,
    Piece,
    Move,
    BOARD_SIZE,
    RED,
    BLACK,
    DRAW_LIMIT,
    inside,
    opponent,
)

class Board(BoardSetup):
    def copy(self):
        new_board = Board()
        new_board.grid = [row[:] for row in self.grid]
        return new_board

    def get_moves(self, color):
        captures = []
        simple_moves = []

        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.grid[row][col]
                if piece is None or piece.color != color:
                    continue

                self._find_jumps(piece, (row, col), (row, col), [(row, col)], [], captures)

                for dr in piece.directions():
                    for dc in (-1, 1):
                        nr = row + dr
                        nc = col + dc
                        if inside(nr, nc) and self.grid[nr][nc] is None:
                            simple_moves.append(Move([(row, col), (nr, nc)]))

        if len(captures) > 0:
            return captures
        return simple_moves

    def get_moves_from(self, color, row, col):
        all_moves = self.get_moves(color)
        piece_moves = []
        for move in all_moves:
            if move.start == (row, col):
                piece_moves.append(move)
        return piece_moves

    def _find_jumps(self, piece, start, pos, path, captured, results):
        row, col = pos
        found_jump = False

        for dr in piece.directions():
            for dc in (-1, 1):
                mid_r = row + dr
                mid_c = col + dc
                land_r = row + 2 * dr
                land_c = col + 2 * dc

                if not inside(land_r, land_c):
                    continue

                mid_piece = self.grid[mid_r][mid_c]
                has_enemy = (
                    mid_piece is not None
                    and mid_piece.color != piece.color
                    and (mid_r, mid_c) not in captured
                )
                land_empty = (
                    self.grid[land_r][land_c] is None
                    or (land_r, land_c) == start
                )

                if has_enemy and land_empty:
                    found_jump = True
                    new_path = path + [(land_r, land_c)]
                    new_captured = captured + [(mid_r, mid_c)]

                    if not piece.king and land_r == self._king_row(piece.color):
                        results.append(Move(new_path, new_captured))
                    else:
                        self._find_jumps(
                            piece, start, (land_r, land_c), new_path, new_captured, results
                        )

        if not found_jump and len(path) > 1:
            results.append(Move(path, captured))

    def _king_row(self, color):
        if color == RED:
            return 0
        return BOARD_SIZE - 1

    def apply(self, move):
        new_board = self.copy()
        sr, sc = move.start
        er, ec = move.end
        piece = new_board.grid[sr][sc]

        new_board.grid[sr][sc] = None
        for cr, cc in move.captured:
            new_board.grid[cr][cc] = None

        if not piece.king and er == self._king_row(piece.color):
            piece = Piece(piece.color, king=True)

        new_board.grid[er][ec] = piece
        return new_board

    def winner(self, current_turn, moves_without_progress=0):
        if moves_without_progress >= DRAW_LIMIT:
            return "draw"
        if self.count(RED) == 0:
            return BLACK
        if self.count(BLACK) == 0:
            return RED
        if len(self.get_moves(current_turn)) == 0:
            return opponent(current_turn)
        return None
