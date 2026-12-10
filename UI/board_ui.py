import pygame
from UI.theme import BOARD_SIZE, HUD_HEIGHT

ROWS, COLS = 8, 8


class BoardUI:
    def __init__(self, offset_x=0, offset_y=HUD_HEIGHT, board_size=BOARD_SIZE):
        self.offset_x = offset_x
        self.offset_y = offset_y
        self.board_size = board_size
        self.sq = board_size // COLS
        self._highlight_surf = pygame.Surface((self.sq, self.sq), pygame.SRCALPHA)

    def pixel_to_cell(self, mouse_pos):
        """Convert screen (x, y) click to (row, col), or None if outside the board."""
        x, y = mouse_pos
        rel_x = x - self.offset_x
        rel_y = y - self.offset_y
        if 0 <= rel_x < self.board_size and 0 <= rel_y < self.board_size:
            return rel_y // self.sq, rel_x // self.sq
        return None

    def cell_to_topleft(self, row, col):
        return self.offset_x + col * self.sq, self.offset_y + row * self.sq

    def cell_to_center(self, row, col):
        tx, ty = self.cell_to_topleft(row, col)
        return tx + self.sq // 2, ty + self.sq // 2

    def _draw_squares(self, win, theme):
        for r in range(ROWS):
            for c in range(COLS):
                color = theme["light_sq"] if (r + c) % 2 == 0 else theme["dark_sq"]
                tx, ty = self.cell_to_topleft(r, c)
                pygame.draw.rect(win, color, (tx, ty, self.sq, self.sq))

    def _draw_square_tint(self, win, cell, rgba):
        self._highlight_surf.fill(rgba)
        win.blit(self._highlight_surf, self.cell_to_topleft(*cell))

    def draw_piece_at(self, win, code, cx, cy, theme, is_selected=False):
        #Draw a single piece ('B', 'BK', 'W', 'WK') centered at (cx, cy)
        r = self.sq // 2 - 11
        pos = (int(cx), int(cy))
        is_black = code.startswith(("B", "R"))
        body_color = theme["black"] if is_black else theme["white"]
        groove_color = (82, 82, 86) if is_black else theme["outline"]
        is_king = code.endswith("K")

        if is_selected:
            pygame.draw.circle(win, theme["accent"], pos, r + 5)

        pygame.draw.circle(win, (15, 12, 10), (pos[0] + 2, pos[1] + 3), r + 1)
        pygame.draw.circle(win, theme["outline"], pos, r + 2)
        pygame.draw.circle(win, body_color, pos, r)
        pygame.draw.circle(win, groove_color, pos, int(r * 0.72), 2)

        if is_king:
            dot_r = int(r * 0.36)
            pygame.draw.circle(win, theme["accent"], pos, dot_r)
            pygame.draw.circle(win, theme["outline"], pos, dot_r, 2)

    def _draw_valid_moves(self, win, valid_moves, theme):
        is_dict = isinstance(valid_moves, dict)
        for cell in valid_moves:
            cx, cy = self.cell_to_center(*cell)
            is_capture = is_dict and bool(valid_moves[cell])
            if is_capture:
                pygame.draw.circle(win, theme["accent"], (cx, cy), 18, 4)
            else:
                pygame.draw.circle(win, theme["valid"], (cx, cy), 11)

    def draw(
        self,
        win,
        board_grid,
        theme,
        selected=None,
        valid_moves=(),
        hover_cell=None,
        skip_cell=None,
    ):
        self._draw_squares(win, theme)

        if hover_cell is not None and hover_cell != selected:
            if (hover_cell[0] + hover_cell[1]) % 2 == 1:
                self._draw_square_tint(win, hover_cell, (*theme["accent"], 45))

        if selected is not None:
            self._draw_square_tint(win, selected, (*theme["accent"], 95))

        for r in range(ROWS):
            for c in range(COLS):
                if skip_cell == (r, c):
                    continue
                code = board_grid[r][c]
                if code is not None:
                    cx, cy = self.cell_to_center(r, c)
                    self.draw_piece_at(
                        win, code, cx, cy, theme, is_selected=(selected == (r, c))
                    )

        self._draw_valid_moves(win, valid_moves, theme)

    def animate_move(
        self, win, board_grid, path, piece_code, theme, clock, frames_per_step=22
    ):
        """Smoothly slide a piece along a list of (row, col) waypoints."""
        if not path or len(path) < 2:
            return

        origin = path[0]
        for i in range(len(path) - 1):
            sx, sy = self.cell_to_center(*path[i])
            ex, ey = self.cell_to_center(*path[i + 1])

            for step in range(1, frames_per_step + 1):
                pygame.event.pump()
                t = step / frames_per_step
                eased = t * t * (3 - 2 * t)
                cx = sx + (ex - sx) * eased
                cy = sy + (ey - sy) * eased

                self.draw(win, board_grid, theme, selected=origin, skip_cell=origin)
                self.draw_piece_at(win, piece_code, cx, cy, theme, is_selected=True)
                pygame.display.flip()
                clock.tick(60)