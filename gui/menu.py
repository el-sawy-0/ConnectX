
import pygame

from gui.components import WIDTH, HEIGHT, WHITE, BLUE, BLACK


class MainMenu:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("ConnectX - Main Menu")

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("Arial", 55, bold=True)
        self.font = pygame.font.SysFont("Arial", 27, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 20)

        self.mode = "human_vs_ai"
        self.difficulty = "medium"

        self.buttons = {}

    def draw_text(self, text, font, color, center):

        surface = font.render(text, True, color)
        rect = surface.get_rect(center=center)

        self.screen.blit(surface, rect)

    def draw_button(self, name, text, rect, selected=False):

        rect = pygame.Rect(rect)

        color = (40, 150, 220) if selected else (65, 75, 100)

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            border_radius=10
        )

        pygame.draw.rect(
            self.screen,
            WHITE,
            rect,
            width=2,
            border_radius=10
        )

        self.draw_text(
            text,
            self.font,
            WHITE,
            rect.center
        )

        self.buttons[name] = rect


    def draw(self):

        self.screen.fill((18, 22, 38))

        self.draw_text(
            "CONNECT X",
            self.title_font,
            WHITE,
            (WIDTH // 2, 90)
        )

        self.draw_text(
            "INTELLIGENT GAME AGENT",
            self.small_font,
            (170, 180, 200),
            (WIDTH // 2, 140)
        )

        # Game mode
        self.draw_text(
            "SELECT GAME MODE",
            self.font,
            WHITE,
            (WIDTH // 2, 220)
        )

        self.draw_button(
            "ai",
            "Human vs AI",
            (110, 260, 220, 55),
            self.mode == "human_vs_ai"
        )

        self.draw_button(
            "human",
            "Human vs Human",
            (370, 260, 220, 55),
            self.mode == "human_vs_human"
        )

        # Difficulty
        self.draw_text(
            "SELECT DIFFICULTY",
            self.font,
            WHITE,
            (WIDTH // 2, 370)
        )

        difficulties = ["easy", "medium", "hard"]

        for i, level in enumerate(difficulties):

            self.draw_button(
                level,
                level.upper(),
                (100 + i * 170, 410, 150, 50),
                self.difficulty == level
            )

        # Play button
        self.draw_button(
            "play",
            "PLAY",
            (250, 510, 200, 60)
        )

        self.draw_button(
            "exit",
            "EXIT",
            (250, 580, 200, 45)
        )

        pygame.display.update()

    def handle_click(self, pos):

        for name, rect in self.buttons.items():

            if rect.collidepoint(pos):

                if name == "ai":
                    self.mode = "human_vs_ai"

                elif name == "human":
                    self.mode = "human_vs_human"

                elif name in ["easy", "medium", "hard"]:
                    self.difficulty = name

                elif name == "play":
                    return self.mode, self.difficulty

                elif name == "exit":
                    return "quit"

        return None

    def run(self):

        while True:

            self.clock.tick(60)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return "quit"

                if event.type == pygame.MOUSEBUTTONDOWN:

                    result = self.handle_click(event.pos)

                    if result is not None:
                        return result

            self.draw()
