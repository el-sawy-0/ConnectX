
from game.board import (
    create_board,
    get_next_open_row,
    drop_piece,
    is_valid_location,
    copy_board,
    RED,
    YELLOW,
    ROWS,
    COLS,
)

from game.rules import winning_move


class GameEngine:

    def __init__(self):
        self.board = create_board()
        self.current_player = RED
        self.game_over = False
        self.winner = None

    def make_move(self, col):

        # Reject moves if the game has already ended
        if self.game_over:
            return False

        # Check whether the selected column is valid
        if not is_valid_location(self.board, col):
            return False

        # Find the lowest empty row
        row = get_next_open_row(self.board, col)

        # Drop the current player's piece
        drop_piece(self.board, row, col, self.current_player)

        # Check for a winner
        if winning_move(self.board, self.current_player):
            self.game_over = True
            self.winner = self.current_player
            return True

        # Check for a draw
        if all(
            self.board[0][c] != 0
            for c in range(COLS)
        ):
            self.game_over = True
            self.winner = None
            return True

        # Switch player
        self.current_player = (
            YELLOW if self.current_player == RED else RED
        )

        return True

    def reset(self):
        self.board = create_board()
        self.current_player = RED
        self.game_over = False
        self.winner = None

    def get_valid_moves(self):
        return [
            col
            for col in range(COLS)
            if is_valid_location(self.board, col)
        ]

    def get_board_copy(self):
        return copy_board(self.board)
