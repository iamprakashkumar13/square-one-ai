import chess
import time

VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0
}

TIME_LIMIT = 0.25
INF = 1000000


def evaluate(board):
    score = 0

    for square, piece in board.piece_map().items():
        value = VALUES[piece.piece_type]

        file = chess.square_file(square)
        rank = chess.square_rank(square)

        center = 7 - abs(file - 3.5) - abs(rank - 3.5)

        if piece.piece_type == chess.KNIGHT:
            value += 12 * center

        elif piece.piece_type == chess.BISHOP:
            value += 7 * center

        elif piece.piece_type == chess.PAWN:
            advance = rank if piece.color else 7 - rank
            value += 8 * advance
            value += 4 * center

        elif piece.piece_type == chess.KING:
            home = 0 if piece.color else 7
            if rank == home and file in (2, 6):
                value += 30

        score += value if piece.color else -value

    return score if board.turn == chess.WHITE else -score


def move_priority(board, move):
    score = 0

    if board.is_capture(move):
        victim = board.piece_at(move.to_square)
        attacker = board.piece_at(move.from_square)

        victim_value = VALUES[victim.piece_type] if victim else 100
        attacker_value = VALUES[attacker.piece_type] if attacker else 0

        score += 10000 + 10 * victim_value - attacker_value

    if move.promotion:
        score += VALUES[move.promotion]

    if board.is_castling(move):
        score += 100

    return score


def ordered_moves(board):
    return sorted(
        board.legal_moves,
        key=lambda m: move_priority(board, m),
        reverse=True
    )


def search(board, depth, alpha, beta, deadline, ply):
    if time.monotonic() >= deadline:
        raise TimeoutError

    moves = ordered_moves(board)

    if not moves:
        return -100000 + ply if board.is_check() else 0

    if board.is_insufficient_material():
        return 0

    if depth == 0:
        return evaluate(board)

    best = -INF

    for move in moves:
        board.push(move)

        try:
            score = -search(
                board,
                depth - 1,
                -beta,
                -alpha,
                deadline,
                ply + 1
            )
        finally:
            board.pop()

        best = max(best, score)
        alpha = max(alpha, score)

        if alpha >= beta:
            break

    return best


def get_move(fen: str) -> str:
    board = chess.Board(fen)
    moves = ordered_moves(board)

    if not moves:
        return ""

    best_move = moves[0]
    deadline = time.monotonic() + TIME_LIMIT

    # Iterative deepening
    for depth in range(1, 6):
        try:
            alpha = -INF
            current_best = best_move

            root_moves = [best_move] + [
                m for m in moves if m != best_move
            ]

            for move in root_moves:
                board.push(move)

                try:
                    score = -search(
                        board,
                        depth - 1,
                        -INF,
                        -alpha,
                        deadline,
                        1
                    )
                finally:
                    board.pop()

                if score > alpha:
                    alpha = score
                    current_best = move

            best_move = current_best

        except TimeoutError:
            break

    return best_move.uci()
