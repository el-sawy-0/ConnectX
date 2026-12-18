
from game.board import create_board, RED, YELLOW, drop_piece
from game.rules import winning_move


def test_horizontal_win():
    board = create_board()

    for col in range(4):
        drop_piece(board, 5, col, RED)

    assert winning_move(board, RED)


def test_vertical_win():
    board = create_board()

    for row in range(2, 6):
        drop_piece(board, row, 3, RED)

    assert winning_move(board, RED)


def test_diagonal_down_win():
    board = create_board()

    for i in range(4):
        drop_piece(board, i, i, RED)

    assert winning_move(board, RED)


def test_diagonal_up_win():
    board = create_board()

    for i in range(4):
        drop_piece(board, 5 - i, i, RED)

    assert winning_move(board, RED)


def test_no_winner():
    board = create_board()

    drop_piece(board, 5, 0, RED)
    drop_piece(board, 5, 1, YELLOW)

    assert not winning_move(board, RED)
