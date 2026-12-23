# Task 2 — Offline Chess Bot

## Architecture

The bot uses a deterministic search-based approach
to select chess moves from a given FEN position.

## Search Strategy

- Negamax search with alpha-beta pruning
- Iterative deepening up to depth 5
- Capture and promotion prioritization
- Time-bounded search

## Evaluation Function

- Material balance
- Piece centralization
- Pawn advancement
- Basic king safety

## Training Data

No training data or pretrained weights are used.
The bot relies entirely on chess rules, heuristic
evaluation and search.

## Interface

get_move(fen: str) -> str

Returns a legal chess move in UCI notation
for a non-terminal position.

## Dependencies

- python-chess

## Execution

The bot operates offline without external APIs,
internet access or external chess engines.
