
import time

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
from ai.minimax import get_valid_moves, order_moves


def search(
    board,
    depth,
    maximizing_player,
    use_alpha_beta,
    use_move_ordering,
    alpha=float("-inf"),
    beta=float("inf"),
    stats=None,
):
    if stats is None:
        stats = {"nodes": 0, "pruned": 0}

    stats["nodes"] += 1

    valid_moves = get_valid_moves(board)

    red_wins = winning_move(board, RED)
    yellow_wins = winning_move(board, YELLOW)

    if depth == 0 or red_wins or yellow_wins or not valid_moves:
        if red_wins:
            return 100000, stats

        if yellow_wins:
            return -100000, stats

        return evaluate_board(board, RED), stats

    if use_move_ordering:
        valid_moves = order_moves(valid_moves)

    if maximizing_player:
        value = float("-inf")
        piece = RED
    else:
        value = float("inf")
        piece = YELLOW

    for index, col in enumerate(valid_moves):
        row = get_next_open_row(board, col)
        child = copy_board(board)
        drop_piece(child, row, col, piece)

        score, stats = search(
            child,
            depth - 1,
            not maximizing_player,
            use_alpha_beta,
            use_move_ordering,
            alpha,
            beta,
            stats,
        )

        if maximizing_player:
            value = max(value, score)
            alpha = max(alpha, value)
        else:
            value = min(value, score)
            beta = min(beta, value)

        if use_alpha_beta and alpha >= beta:
            stats["pruned"] += len(valid_moves) - index - 1
            break

    return value, stats


def run_benchmark(board, depth=4, repeats=3):
    configurations = [
        ("Minimax", False, False),
        ("Alpha-Beta", True, False),
        ("Alpha-Beta + Move Ordering", True, True),
    ]

    results = []

    for name, use_alpha_beta, use_move_ordering in configurations:
        samples, node_counts, prune_counts, scores = [], [], [], []
        for _ in range(max(1, repeats)):
            stats = {"nodes": 0, "pruned": 0}
            start = time.perf_counter()
            score, stats = search(copy_board(board), depth, True,
                                  use_alpha_beta, use_move_ordering, stats=stats)
            samples.append(time.perf_counter() - start)
            node_counts.append(stats["nodes"])
            prune_counts.append(stats["pruned"])
            scores.append(score)
        if len(set(scores)) != 1:
            raise AssertionError(f"Inconsistent scores for {name}: {scores}")

        results.append({
            "algorithm": name,
            "score": scores[0],
            "nodes": sum(node_counts) // len(node_counts),
            "pruned": sum(prune_counts) // len(prune_counts),
            "time_seconds": sum(samples) / len(samples),
        })

    return results
