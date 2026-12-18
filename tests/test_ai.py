
from game.board import create_board, RED, YELLOW
from ai.evaluation import evaluate_board


def test_center_control():
    board = create_board()

    board[5][3] = RED

    assert evaluate_board(board, RED) > 0


def test_three_connected_pieces():
    board = create_board()

    board[5][0] = RED
    board[5][1] = RED
    board[5][2] = RED

    red_score = evaluate_board(board, RED)
    yellow_score = evaluate_board(board, YELLOW)

    assert red_score > yellow_score



from ai.minimax import minimax


def test_minimax_returns_valid_column():
    board = create_board()

    col, score = minimax(
        board,
        depth=2,
        alpha=float("-inf"),
        beta=float("inf"),
        maximizing_player=True
    )

    assert col in range(7)
    assert isinstance(score, (int, float))


def test_minimax_takes_winning_move():
    board = create_board()

    board[5][0] = RED
    board[5][1] = RED
    board[5][2] = RED

    col, score = minimax(
        board,
        depth=2,
        alpha=float("-inf"),
        beta=float("inf"),
        maximizing_player=True
    )

    assert col == 3
    assert score == 100000



from ai.minimax import order_moves


def test_move_ordering():
    moves = [0, 1, 2, 3, 4, 5, 6]

    ordered = order_moves(moves)

    assert ordered == [3, 2, 4, 1, 5, 0, 6]


def test_minimax_blocks_immediate_opponent_win():
    board = create_board()
    board[5][0:3] = [YELLOW] * 3
    col, _ = minimax(board, 2, float('-inf'), float('inf'), True)
    assert col == 3


def test_search_variants_have_equivalent_scores():
    from ai.benchmark import search
    board = create_board()
    board[5][3] = RED
    scores = [search(board, 3, True, ab, ordering)[0]
              for ab, ordering in [(False, False), (True, False), (True, True)]]
    assert scores[0] == scores[1] == scores[2]


from ai.benchmark import run_benchmark


def test_benchmark_returns_three_results():
    board = create_board()

    results = run_benchmark(board, depth=2)

    assert len(results) == 3

    for result in results:
        assert result["nodes"] > 0
        assert result["time_seconds"] >= 0
