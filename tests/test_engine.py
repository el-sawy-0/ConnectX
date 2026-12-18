
from game.engine import GameEngine
from game.board import RED, YELLOW


def test_initial_state():
    game = GameEngine()

    assert game.current_player == RED
    assert game.game_over is False
    assert game.winner is None


def test_player_switch():
    game = GameEngine()

    assert game.make_move(3)
    assert game.current_player == YELLOW


def test_invalid_move():
    game = GameEngine()

    assert not game.make_move(-1)
    assert game.current_player == RED


def test_winner_detection():
    game = GameEngine()

    # Prepare a board with three RED pieces
    game.board[5][0] = RED
    game.board[5][1] = RED
    game.board[5][2] = RED

    assert game.make_move(3)

    assert game.game_over is True
    assert game.winner == RED


def test_reset():
    game = GameEngine()

    game.make_move(3)
    game.reset()

    assert game.current_player == RED
    assert game.game_over is False
    assert game.winner is None
    assert game.get_valid_moves() == [0, 1, 2, 3, 4, 5, 6]


def test_moves_after_win_are_rejected():
    game = GameEngine()
    game.board[5][0:3] = [RED] * 3
    assert game.make_move(3)
    assert not game.make_move(4)
    assert game.winner == RED


def test_draw_detection():
    game = GameEngine()
    # Full alternating columns without any four-in-a-row.
    game.board = [
        [RED, RED, YELLOW, RED, RED, YELLOW, RED],
        [YELLOW, YELLOW, RED, YELLOW, YELLOW, RED, YELLOW],
        [RED, RED, YELLOW, RED, RED, YELLOW, RED],
        [YELLOW, YELLOW, RED, YELLOW, YELLOW, RED, YELLOW],
        [RED, RED, YELLOW, RED, RED, YELLOW, RED],
        [YELLOW, YELLOW, RED, YELLOW, YELLOW, RED, YELLOW],
    ]
    # Ensure the final move fills the last empty cell and creates no win.
    game.board[0][0] = 0
    game.current_player = RED
    assert game.make_move(0)
    assert game.game_over and game.winner is None
