# Chess Variation Trainer CLI

A local-first command-line tool that drills chess opening variations from PGN files. It shows you the position, asks for the next move in SAN notation, validates it against the PGN line, tracks correct and incorrect answers, and repeats moves you miss until you know them. Progress is stored in a local JSON file. No account, no network, no telemetry.

This tool was built by Asdale Dynamics, LLC as part of its open-source tools for authors, students, and self-learners.

## Usage

Run from the source folder (no installation required):

```bash
python3 -m chess_trainer drill games/sample.pgn
```

Drill a specific game in a multi-game PGN file:

```bash
python3 -m chess_trainer drill openings.pgn --game 2
```

Or install the package and use the `chess-variation-trainer` command:

```bash
pip install .
chess-variation-trainer drill games/sample.pgn
chess-variation-trainer drill openings.pgn --game 2
chess-variation-trainer stats
chess-variation-trainer reset
```

While drilling, type the next move in SAN (for example `e4`, `Nf3`, `cxd4`) and press Enter. Type `hint` to see the expected move, or `q` to quit and save your progress.

## How it works

- `drill <pgn>` reads the first game in the PGN file and walks its mainline move by move.
- At each step it prints the board and waits for your move. Your input is parsed against the current position, so only legal moves in that position are accepted.
- Correct answers are counted; wrong answers are repeated at the end of the pass, up to three attempts per move.
- Results are saved to `.chess_trainer_progress.json` in the current folder (use `--storage` to pick another path). Use `stats` to review progress and `reset` to start over.

## Tests

```bash
python3 -m pytest -q
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Built by Asdale Dynamics, LLC.
