STATUS
======

What was built
--------------
A local-first Python CLI that drills chess opening variations from PGN files. It walks the mainline of a PGN game move by move, shows the board, validates the user's move in SAN against the expected PGN move, tracks correct and incorrect answers, repeats missed moves (up to 3 attempts each), and persists progress to a local JSON file.

Files
-----
- chess_trainer/__init__.py   - package version
- chess_trainer/__main__.py   - enables `python3 -m chess_trainer`
- chess_trainer/cli.py        - argparse CLI: drill, stats, reset
- chess_trainer/pgn.py        - PGN loading and mainline SAN extraction
- chess_trainer/moves.py      - move validation, drill session, repetition logic
- chess_trainer/storage.py    - local JSON progress storage
- tests/fixtures/sample.pgn   - Sicilian Najdorf sample game (10 moves)
- tests/test_move_validation.py - SAN validation and session logic tests
- tests/test_pgn.py           - PGN loading tests
- tests/test_storage.py       - JSON storage round-trip tests
- pyproject.toml              - project metadata and `chess-variation-trainer` entry point
- README.md                   - usage, how it works, tests, license, Asdale Dynamics credit
- LICENSE                     - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- idea.md                     - product idea verdict (VERDICT: BUILD)
- STATUS.md                   - this file

How to run
----------
From the project folder:

    python3 -m chess_trainer drill games/sample.pgn
    python3 -m chess_trainer stats
    python3 -m chess_trainer reset

Or install and use the console script:

    pip install .
    chess-variation-trainer drill games/sample.pgn --game 0
    chess-variation-trainer stats
    chess-variation-trainer reset

During a drill, type the next move in SAN (e.g. `e4`, `Nf3`), `hint` to reveal the expected move, or `q` to quit. Progress is saved to `.chess_trainer_progress.json` in the current folder; override with `--storage`.

Verification results
--------------------
- `python3 -m pytest -q`: 11 passed, 0 failed (move validation, PGN parsing, JSON storage)
- End-to-end drill of all 10 sample moves: exit code 0, session summary correct
- Miss and invalid-input paths handled without crashing
- `stats` and `reset` subcommands verified
- Python 3.13.5, python-chess 1.11.2, pytest 9.1.1

Known gaps
----------
- Only the mainline of the selected game is drilled; PGN side variations are not offered as separate drills.
- A move is considered known after one correct answer; no spaced-repetition scheduling.
- Storage keyed by absolute PGN path, so moving the file creates a fresh entry.
- No packaging/publishing; intended for local use only per the project scope.
