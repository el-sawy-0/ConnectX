
from game.board import ROWS, COLS

def winning_move(board, piece):
    # 1. Check Horizontal
    for row in range(ROWS):
        for col in range(COLS - 3):

            if (
                board[row][col] == piece
                and board[row][col + 1] == piece
                and board[row][col + 2] == piece
                and board[row][col + 3] == piece
            ):
                return True

    # 2. Check Vertical
    for row in range(ROWS - 3):
        for col in range(COLS):

            if (
                board[row][col] == piece
                and board[row + 1][col] == piece
                and board[row + 2][col] == piece
                and board[row + 3][col] == piece
            ):
                return True

    # 3. Check Diagonal Down
    for row in range(ROWS - 3):
        for col in range(COLS - 3):

            if (
                board[row][col] == piece
                and board[row + 1][col + 1] == piece
                and board[row + 2][col + 2] == piece
                and board[row + 3][col + 3] == piece
            ):
                return True

    # 4. Check Diagonal Up
    for row in range(3, ROWS):
        for col in range(COLS - 3):

            if (
                board[row][col] == piece
                and board[row - 1][col + 1] == piece
                and board[row - 2][col + 2] == piece
                and board[row - 3][col + 3] == piece
            ):
                return True

    return False
