
from game.board import (
    RED,
    YELLOW,
    COLS,
    copy_board,
    drop_piece,
    get_next_open_row,
)

from game.rules import winning_move
from ai.evaluation import evaluate_board


def get_valid_moves(board):
    return [
        col
        for col in range(COLS)
        if board[0][col] == 0
    ]


def order_moves(valid_moves):
    center = COLS // 2

    return sorted(
        valid_moves,
        key=lambda col: abs(center - col)
    )


def minimax(board, depth, alpha, beta, maximizing_player):

    valid_moves = order_moves(get_valid_moves(board))

    is_terminal = (
        winning_move(board, RED)
        or winning_move(board, YELLOW)
        or len(valid_moves) == 0
    )

    if depth <= 0 or is_terminal:

        if winning_move(board, RED):
            return None, 100000

        elif winning_move(board, YELLOW):
            return None, -100000

        else:
            return None, evaluate_board(board, RED)

    if maximizing_player:

        value = float("-inf")
        best_col = valid_moves[0]

        for col in valid_moves:

            row = get_next_open_row(board, col)

            temp_board = copy_board(board)
            drop_piece(temp_board, row, col, RED)

            new_score = minimax(
                temp_board,
                depth - 1,
                alpha,
                beta,
                False
            )[1]

            if new_score > value:
                value = new_score
                best_col = col

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return best_col, value

    else:

        value = float("inf")
        best_col = valid_moves[0]

        for col in valid_moves:

            row = get_next_open_row(board, col)

            temp_board = copy_board(board)
            drop_piece(temp_board, row, col, YELLOW)

            new_score = minimax(
                temp_board,
                depth - 1,
                alpha,
                beta,
                True
            )[1]

            if new_score < value:
                value = new_score
                best_col = col

            beta = min(beta, value)

            if alpha >= beta:
                break

        return best_col, value
