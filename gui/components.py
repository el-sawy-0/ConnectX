
import pygame

# Window settings
WIDTH = 700
HEIGHT = 650

# Board settings
ROWS = 6
COLS = 7
SQUARE_SIZE = 80

RADIUS = SQUARE_SIZE // 2 - 5

# Colors (RGB)
BLUE = (30, 70, 150)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (220, 40, 40)
YELLOW = (240, 210, 30)
GRAY = (180, 180, 180)


def draw_board(screen, board):
    screen.fill(BLACK)

    # Draw board background
    pygame.draw.rect(
        screen,
        BLUE,
        (0, SQUARE_SIZE, COLS * SQUARE_SIZE, ROWS * SQUARE_SIZE)
    )

    # Draw pieces
    for row in range(ROWS):
        for col in range(COLS):

            x = col * SQUARE_SIZE + SQUARE_SIZE // 2
            y = (row + 1) * SQUARE_SIZE + SQUARE_SIZE // 2

            if board[row][col] == 1:
                color = RED
            elif board[row][col] == 2:
                color = YELLOW
            else:
                color = BLACK

            pygame.draw.circle(screen, color, (x, y), RADIUS)

    pygame.display.update()


def draw_status(screen, message, color=WHITE):
    font = pygame.font.SysFont("Arial", 30, bold=True)

    text = font.render(message, True, color)

    text_rect = text.get_rect(
        center=(WIDTH // 2, 35)
    )

    screen.blit(text, text_rect)
