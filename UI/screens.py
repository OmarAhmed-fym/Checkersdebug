import pygame
from UI.theme import WIDTH, HUD_HEIGHT, BOARD_SIZE


class Button:
    def __init__(self, x, y, w, h, text, action):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.action = action

    def draw(self, win, font, theme, selected=False):
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        fill = theme["btn_hover"] if (hovered or selected) else theme["btn"]
        border = theme["accent"] if (hovered or selected) else theme["outline"]

        pygame.draw.rect(win, fill, self.rect)
        pygame.draw.rect(win, border, self.rect, 3 if selected else 2)

        label = font.render(self.text, True, theme["text"])
        win.blit(label, label.get_rect(center=self.rect.center))

    def is_clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )


class ScreenUI:
    def __init__(self, fonts):
        self.fonts = fonts
        cx = WIDTH // 2 # Center x-coordinate for buttons

        # Main Menu screen
        self.menu_buttons = [
            Button(cx - 130, 290, 260, 58, "Play vs Computer", "PLAY"),
            Button(cx - 130, 370, 260, 58, "Quit", "QUIT"),
        ]

        # AI Difficulty screen
        self.difficulty_buttons = [
            Button(cx - 140, 240, 280, 58, "Easy", "DIFF_Easy"),
            Button(cx - 140, 315, 280, 58, "Medium", "DIFF_Medium"),
            Button(cx - 140, 390, 280, 58, "Hard", "DIFF_Hard"),
            Button(cx - 100, 485, 200, 50, "Back", "MENU"),
        ]

        # Game Over overlay
        self.gameover_buttons = [
            Button(cx - 120, HUD_HEIGHT + 340, 240, 52, "Play Again", "RESET"),
            Button(cx - 120, HUD_HEIGHT + 408, 240, 52, "Main Menu", "MENU"),
        ]

    def handle_click(self, event, state):
        """Return the action string of the clicked button for the active screen, or None."""
        group = {
            "MENU": self.menu_buttons,
            "DIFFICULTY": self.difficulty_buttons,
            "GAME_OVER": self.gameover_buttons,
        }.get(state, [])

        for btn in group:
            if btn.is_clicked(event):
                return btn.action
        return None

    def draw_menu(self, win, theme):
        win.fill(theme["bg"])
        title = self.fonts["title"].render("CHECKERS", True, theme["accent"])
        win.blit(title, title.get_rect(center=(WIDTH // 2, 180)))

        for btn in self.menu_buttons:
            btn.draw(win, self.fonts["body"], theme)

    def draw_difficulty(self, win, theme, current_difficulty):
        win.fill(theme["bg"])
        heading = self.fonts["heading"].render("Choose AI Difficulty", True, theme["accent"])
        win.blit(heading, heading.get_rect(center=(WIDTH // 2, 165)))

        for btn in self.difficulty_buttons:
            is_current = btn.action == f"DIFF_{current_difficulty}"
            btn.draw(win, self.fonts["body"], theme, selected=is_current)

    def draw_game_over(self, win, theme, winner):
        overlay = pygame.Surface((WIDTH, BOARD_SIZE), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 165))
        win.blit(overlay, (0, HUD_HEIGHT))

        title_text = "It's a Draw!" if winner == "Draw" else f"{winner} Wins!"
        msg = self.fonts["title"].render(title_text, True, theme["accent"])
        win.blit(msg, msg.get_rect(center=(WIDTH // 2, HUD_HEIGHT + 260)))

        for btn in self.gameover_buttons:
            btn.draw(win, self.fonts["body"], theme)