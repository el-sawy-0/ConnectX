
from game.board import ROWS, COLS, EMPTY, RED, YELLOW


def evaluate_window(window, piece):
    score = 0
    opponent = RED if piece == YELLOW else YELLOW

    if window.count(piece) == 4:
        score += 100

    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5

    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opponent) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score


def evaluate_board(board, piece):
    score = 0

    # Center column control
    center_col = COLS // 2
    center_count = sum(
        1 for row in range(ROWS)
        if board[row][center_col] == piece
    )
    score += center_count * 3

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = board[row][col:col + 4]
            score += evaluate_window(window, piece)

    # Vertical windows
    for row in range(ROWS - 3):
        for col in range(COLS):
            window = [
                board[row + i][col]
                for i in range(4)
            ]
            score += evaluate_window(window, piece)

    # Diagonal down windows
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = [
                board[row + i][col + i]
                for i in range(4)
            ]
            score += evaluate_window(window, piece)

    # Diagonal up windows
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            window = [
                board[row - i][col + i]
                for i in range(4)
            ]
            score += evaluate_window(window, piece)

    return score
