BOARD_SIZE = 8
RED = "red"
BLACK = "black"
DRAW_LIMIT = 40


def opponent(color):
    if color == RED:
        return BLACK
    return RED


def inside(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def forward_step(color):
    if color == RED:
        return -1
    return 1


class Piece:
    def __init__(self, color, king=False):
        self.color = color
        self.king = king

    def directions(self):
        if self.king:
            return (-1, 1)
        return (forward_step(self.color),)

    def __repr__(self):
        if self.color == RED:
            return "R" if self.king else "r"
        return "B" if self.king else "b"


class Move:
    def __init__(self, path, captured=None):
        self.path = path
        if captured is None:
            self.captured = []
        else:
            self.captured = captured

    @property
    def start(self):
        return self.path[0]

    @property
    def end(self):
        return self.path[-1]

    def is_capture(self):
        return len(self.captured) > 0

    def __repr__(self):
        return f"Move({self.path}, captured={self.captured})"


class BoardSetup:
    def __init__(self):
        self.grid = []
        for _ in range(BOARD_SIZE):
            self.grid.append([None] * BOARD_SIZE)
        self.setup()

    def setup(self):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if (row + col) % 2 == 1:
                    if row < 3:
                        self.grid[row][col] = Piece(BLACK)
                    elif row > 4:
                        self.grid[row][col] = Piece(RED)

    def copy(self):
        new_board = BoardSetup()
        new_board.grid = [row[:] for row in self.grid]
        return new_board

    def get(self, row, col):
        return self.grid[row][col]

    def count(self, color):
        total = 0
        for row in self.grid:
            for piece in row:
                if piece is not None and piece.color == color:
                    total += 1
        return total