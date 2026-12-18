
ROWS = 6
COLS = 7

EMPTY = 0
RED = 1
YELLOW = 2


def create_board(): #Create an empty 6x7 Connect Four board.
    return [
        [EMPTY for _ in range(COLS)]
        for _ in range(ROWS)
    ]


def is_valid_location(board, col): #"""Check whether a column can accept another piece."""
    if not 0 <= col < COLS:
        return False

    return board[0][col] == EMPTY


def get_next_open_row(board, col): # """Return the lowest empty row in a column."""
    if not is_valid_location(board, col):
        return None
    
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            return row

    return None


def drop_piece(board, row, col, piece): #"""Place a piece in a specific empty cell."""
    if not (0 <= row < ROWS and 0 <= col < COLS):
        return False

    if piece not in (RED, YELLOW):
        return False

    if board[row][col] != EMPTY:
        return False

    board[row][col] = piece
    return True


def copy_board(board): #"""Create an independent copy of the board."""
    return [row[:] for row in board]


def print_board(board):
    for row in board:
        print(" ".join(str(cell) for cell in row))

    print("0 1 2 3 4 5 6")
