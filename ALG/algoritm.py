from logic.Rule1 import BLACK, RED

def minimax(board, depth, current_turn):

    winner = board.winner(current_turn)

    if winner == BLACK:
        return 100000, None

    if winner == RED:
        return -100000, None

    if winner == "draw":
        return 0, None

    if depth == 0:
        return board.evaluate(), None

    moves = board.get_moves(current_turn)

    if current_turn == BLACK:

        max_eval = float('-inf')
        best_move = None

        for move in moves:
            new_board = board.apply(move)

            evaluation, _ = minimax(
                new_board,
                depth - 1,
                RED
            )

            if evaluation > max_eval:
                max_eval = evaluation
                best_move = move

        return max_eval, best_move

    else:

        min_eval = float('inf')
        best_move = None

        for move in moves:
            new_board = board.apply(move)

            evaluation, _ = minimax(
                new_board,
                depth - 1,
                BLACK
            )

            if evaluation < min_eval:
                min_eval = evaluation
                best_move = move

        return min_eval, best_move