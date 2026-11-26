import sys

from .moves import DrillSession, build_move_records
from .pgn import load_games
from .storage import Storage


def build_parser():
    import argparse

    parser = argparse.ArgumentParser(
        prog="chess-variation-trainer",
        description="Drill chess opening variations from PGN files.",
    )
    parser.add_argument(
        "--storage",
        default=".chess_trainer_progress.json",
        help="Path to the JSON progress file (default: .chess_trainer_progress.json in the current folder)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    drill = sub.add_parser("drill", help="Drill a PGN game's mainline moves")
    drill.add_argument("pgn", help="Path to a PGN file")
    drill.add_argument("--game", type=int, default=0, help="Zero-based game index (default: 0)")

    sub.add_parser("stats", help="Show stored drill progress")
    sub.add_parser("reset", help="Clear stored drill progress")

    return parser


def cmd_drill(args):
    games = load_games(args.pgn)
    if not games:
        print(f"No games found in {args.pgn}")
        return 1
    if args.game < 0 or args.game >= len(games):
        print(f"Game {args.game} not found; {args.pgn} has {len(games)} game(s).")
        return 1

    game = games[args.game]
    board = game.board()
    moves = list(game.mainline_moves())
    storage = Storage(args.storage)
    entry = storage.get_or_create(args.pgn, args.game, build_move_records(board, moves))
    session = DrillSession(board, moves, entry["moves"])
    session.run()
    storage.put(args.pgn, args.game, session.records)
    print()
    session.summary()
    return 0


def cmd_stats(args):
    storage = Storage(args.storage)
    data = storage.load()
    entries = data.get("entries", {})
    if not entries:
        print("No progress recorded yet.")
        return 0
    total_correct = 0
    total_incorrect = 0
    total_moves = 0
    for key, entry in entries.items():
        moves = entry.get("moves", [])
        total_moves += len(moves)
        done = 0
        for record in moves:
            total_correct += record.get("correct", 0)
            total_incorrect += record.get("incorrect", 0)
            if record.get("correct", 0) >= 1:
                done += 1
        print(f"{key}: {done}/{len(moves)} moves known")
    print(f"Total: {total_correct} correct, {total_incorrect} incorrect across {total_moves} move records")
    return 0


def cmd_reset(args):
    storage = Storage(args.storage)
    storage.reset()
    print("Progress cleared.")
    return 0


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "drill":
        return cmd_drill(args)
    if args.command == "stats":
        return cmd_stats(args)
    if args.command == "reset":
        return cmd_reset(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
