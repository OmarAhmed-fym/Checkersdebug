from logic.Rule1 import BLACK, RED

def evaluate(board):
    score = 0
    for i in range(8):
        for j in range(8):
            piece = board.grid[i][j]
            if piece is None:
                continue

            if piece.color == BLACK and not piece.king:
                score += 10
                score += i * 1
                if i == 0:
                    score += 2
            elif piece.color == BLACK and piece.king:
                score += 18
            elif piece.color == RED and not piece.king:
                score -= 10
                score -= (7-i) * 1
                if i == 7:
                    score -= 2
            elif piece.color == RED and piece.king:
                score -= 18

            if 2 <= i <= 5 and 2 <= j <= 5:
                if piece.color == BLACK:
                    score += 1
                elif piece.color == RED:
                    score -= 1

    return score
