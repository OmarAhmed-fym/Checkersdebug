import pygame
from UI.theme import WIDTH, HEIGHT, SQUARE_SIZE, THEME, DIFFICULTY_DEPTHS, load_fonts
from UI.board_ui import BoardUI, ROWS, COLS
from UI.screens import ScreenUI
from ALG.algoritm import minimax
from ALG.Evaluation import evaluate
from logic.Rule1 import BLACK, RED
from logic.Rule2 import Board

Board.evaluate = evaluate
SQUARE_SIZE = SQUARE_SIZE // COLS

pygame.init()

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("checkers")
FPS = 60


def get_row_col_from_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col


def main():
    run = True
    clock = pygame.time.Clock()
    board_ui = BoardUI()
    screen_ui = ScreenUI(load_fonts())

    state = "MENU"
    difficulty = "Medium"
    ai_depth = DIFFICULTY_DEPTHS[difficulty]
    winner = None
    game_board = Board()
    turn = RED
    selected = None
    selected_moves = {}

    while run:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if state in ("MENU", "DIFFICULTY", "GAME_OVER"):
                action = screen_ui.handle_click(event, state)
                if action == "PLAY":
                    state = "DIFFICULTY"
                elif action == "QUIT":
                    run = False
                elif action and action.startswith("DIFF_"):
                    difficulty = action.split("_", 1)[1]
                    ai_depth = DIFFICULTY_DEPTHS[difficulty]
                    game_board = Board()
                    turn = RED
                    selected = None
                    selected_moves = {}
                    winner = None
                    state = "PLAYING"
                elif action == "MENU":
                    state = "MENU"
                elif action == "RESET":
                    game_board = Board()
                    turn = RED
                    selected = None
                    selected_moves = {}
                    winner = None
                    state = "PLAYING"

            elif state == "PLAYING":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    state = "MENU"
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and turn == RED:
                    row, col = get_row_col_from_mouse(pygame.mouse.get_pos())
                    if (row, col) in selected_moves:
                        move = selected_moves[(row, col)]
                        ui_grid = [
                            [
                                None if game_board.grid[r][c] is None
                                else ("W" if game_board.grid[r][c].color == BLACK else "B")
                                + ("K" if game_board.grid[r][c].king else "")
                                for c in range(COLS)
                            ]
                            for r in range(ROWS)
                        ]
                        piece_code = ui_grid[selected[0]][selected[1]]
                        board_ui.animate_move(WIN, ui_grid, move.path, piece_code, THEME, clock)

                        game_board = game_board.apply(move)
                        selected = None
                        selected_moves = {}
                        turn = BLACK

                        result = game_board.winner(turn)
                        if result is not None:
                            winner = "Draw" if result == "draw" else ("White" if result == BLACK else "Black")
                            state = "GAME_OVER"
                    else:
                        piece_moves = {m.end: m for m in game_board.get_moves_from(RED, row, col)}
                        if piece_moves:
                            selected = (row, col)
                            selected_moves = piece_moves
                        else:
                            selected = None
                            selected_moves = {}

        if state == "MENU":
            screen_ui.draw_menu(WIN, THEME)
        elif state == "DIFFICULTY":
            screen_ui.draw_difficulty(WIN, THEME, difficulty)
        elif state == "PLAYING":
            ui_grid = [
                [
                    None if game_board.grid[r][c] is None
                    else ("W" if game_board.grid[r][c].color == BLACK else "B")
                    + ("K" if game_board.grid[r][c].king else "")
                    for c in range(COLS)
                ]
                for r in range(ROWS)
            ]
            valid_highlights = {dest: move.captured for dest, move in selected_moves.items()}
            hover_cell = board_ui.pixel_to_cell(pygame.mouse.get_pos())
            board_ui.draw(WIN, ui_grid, THEME, selected=selected, valid_moves=valid_highlights, hover_cell=hover_cell)
            pygame.display.update()

            if turn == BLACK:
                _, ai_move = minimax(game_board, ai_depth, BLACK)
                if ai_move is not None:
                    start_r, start_c = ai_move.start
                    piece_code = ui_grid[start_r][start_c]
                    board_ui.animate_move(WIN, ui_grid, ai_move.path, piece_code, THEME, clock)
                    game_board = game_board.apply(ai_move)

                turn = RED
                result = game_board.winner(turn)
                if result is not None:
                    winner = "Draw" if result == "draw" else ("White" if result == BLACK else "Black")
                    state = "GAME_OVER"
            continue

        elif state == "GAME_OVER":
            ui_grid = [
                [
                    None if game_board.grid[r][c] is None
                    else ("W" if game_board.grid[r][c].color == BLACK else "B")
                    + ("K" if game_board.grid[r][c].king else "")
                    for c in range(COLS)
                ]
                for r in range(ROWS)
            ]
            board_ui.draw(WIN, ui_grid, THEME)
            screen_ui.draw_game_over(WIN, THEME, winner)

        pygame.display.update()

    pygame.quit()


main()