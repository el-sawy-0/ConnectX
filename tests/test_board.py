
from game.board import (
    create_board,
    is_valid_location,
    get_next_open_row,
    drop_piece,
    copy_board,
    RED,
    YELLOW,
    EMPTY,
)


def test_board_dimensions():
    board = create_board()

    assert len(board) == 6
    assert all(len(row) == 7 for row in board)


def test_initial_board_is_empty():
    board = create_board()

    assert all(
        cell == EMPTY
        for row in board
        for cell in row
    )


def test_valid_column():
    board = create_board()

    assert is_valid_location(board, 3)
    assert not is_valid_location(board, -1)
    assert not is_valid_location(board, 7)


def test_piece_falls_to_bottom():
    board = create_board()
    row = get_next_open_row(board, 3)
    assert row == 5
    assert drop_piece(board, row, 3, RED)
    assert board[5][3] == RED


def test_next_piece_stacks_above():
    board = create_board()
    drop_piece(board, 5, 3, RED)
    row = get_next_open_row(board, 3)
    assert row == 4
    drop_piece(board, row, 3, YELLOW)
    assert board[4][3] == YELLOW
    assert board[5][3] == RED


def test_full_column():
    board = create_board()
    for row in range(6):
        assert drop_piece(board, row, 2, RED if row % 2 == 0 else YELLOW)
    assert not is_valid_location(board, 2)


def test_copy_board_is_independent():
    board = create_board()
    copied = copy_board(board)
    copied[5][0] = RED
    assert board[5][0] == EMPTY
