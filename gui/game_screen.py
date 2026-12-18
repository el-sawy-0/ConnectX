
import pygame
import sys

from game.engine import GameEngine
from game.board import RED, YELLOW, COLS
from ai.minimax import minimax

from gui.components import (
    WIDTH,
    HEIGHT,
    SQUARE_SIZE,
    RED as RED_COLOR,
    YELLOW as YELLOW_COLOR,
    WHITE,
    GRAY,
    draw_board,
    draw_status
)


class GameScreen:

    def __init__(self, mode="human_vs_ai", difficulty="medium"):

        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("ConnectX - Intelligent Game Agent")

        self.clock = pygame.time.Clock()

        self.engine = GameEngine()

        self.mode = mode
        self.difficulty = difficulty

        self.depths = {
            "easy": 2,
            "medium": 4,
            "hard": 5
        }

        self.font = pygame.font.SysFont("Arial", 25, bold=True)

        self.running = True

    def get_status(self):

        if self.engine.winner == RED:
            return "RED WINS!", RED_COLOR

        if self.engine.winner == YELLOW:
            return "YELLOW WINS!", YELLOW_COLOR

        if self.engine.game_over:
            return "DRAW!", WHITE

        if self.engine.current_player == RED:
            return "RED'S TURN", RED_COLOR

        return "YELLOW'S TURN", YELLOW_COLOR

        
    def draw(self):

        draw_board(self.screen, self.engine.board)

        message, color = self.get_status()
        draw_status(self.screen, message, color)

        # Menu button
        pygame.draw.rect(
            self.screen,
            GRAY,
            (20, HEIGHT - 55, 110, 40),
            border_radius=8
        )

        menu_text = self.font.render("Menu", True, (0, 0, 0))
        self.screen.blit(menu_text, (45, HEIGHT - 50))

        # Restart button
        pygame.draw.rect(
            self.screen,
            GRAY,
            (WIDTH - 130, HEIGHT - 55, 110, 40),
            border_radius=8
        )

        restart_text = self.font.render("Restart", True, (0, 0, 0))
        self.screen.blit(restart_text, (WIDTH - 120, HEIGHT - 50))

        pygame.display.update()


    def get_column_from_mouse(self, x):

        col = x // SQUARE_SIZE

        if 0 <= col < COLS:
            return col

        return None

    def handle_human_move(self, col):

        if col is None or self.engine.game_over:
            return

        self.engine.make_move(col)

    def handle_ai_move(self):

        if self.engine.game_over:
            return

        if self.engine.current_player != YELLOW:
            return

        board = self.engine.get_board_copy()

        depth = self.depths[self.difficulty]

        best_col, score = minimax(
            board,
            depth,
            float("-inf"),
            float("inf"),
            False
        )

        if best_col is not None:
            self.engine.make_move(best_col)

    def reset_game(self):

        self.engine.reset()

    
    def run(self):

        while self.running:

            self.clock.tick(60)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return "quit"

                if event.type == pygame.MOUSEBUTTONDOWN:

                    x, y = event.pos

                    # Menu button
                    if (
                        20 <= x <= 130
                        and HEIGHT - 55 <= y <= HEIGHT - 15
                    ):
                        return "menu"

                    # Restart button
                    if (
                        WIDTH - 130 <= x <= WIDTH - 20
                        and HEIGHT - 55 <= y <= HEIGHT - 15
                    ):
                        self.reset_game()
                        continue

                    # Human move
                    if y < HEIGHT - 55:

                        col = self.get_column_from_mouse(x)

                        if self.mode == "human_vs_human":
                            self.handle_human_move(col)

                        elif self.mode == "human_vs_ai":
                            if self.engine.current_player == RED:
                                self.handle_human_move(col)

            # AI turn
            if (
                self.mode == "human_vs_ai"
                and self.engine.current_player == YELLOW
                and not self.engine.game_over
            ):
                self.handle_ai_move()

            self.draw()

        return "quit"

