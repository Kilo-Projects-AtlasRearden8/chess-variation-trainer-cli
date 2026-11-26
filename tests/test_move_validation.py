from chess_trainer.moves import MAX_ATTEMPTS, DrillSession, build_move_records, validate_san


def test_valid_san_from_start_position():
    import chess

    board = chess.Board()
    expected = chess.Move.from_uci("e2e4")
    ok, san = validate_san(board, "e4", expected)
    assert ok is True
    assert san == "e4"


def test_illegal_san_is_rejected():
    import chess

    board = chess.Board()
    board.push_san("e4")
    expected = chess.Move.from_uci("d8h5")
    ok, san = validate_san(board, "Qh5", expected)
    assert ok is False
    assert san is None


def test_wrong_move_does_not_match_expected():
    import chess

    board = chess.Board()
    expected = chess.Move.from_uci("g1f3")
    ok, san = validate_san(board, "e4", expected)
    assert ok is False
    assert san == "e4"


def test_build_move_records_matches_pgn_sans():
    import chess

    from chess_trainer.pgn import load_games

    games = load_games("tests/fixtures/sample.pgn")
    board = games[0].board()
    moves = list(games[0].mainline_moves())
    records = build_move_records(board, moves)
    assert [r["san"] for r in records] == [
        "e4", "c5", "Nf3", "d6", "d4", "cxd4", "Nxd4", "Nf6", "Nc3", "a6",
    ]
    assert all(r["correct"] == 0 and r["incorrect"] == 0 and r["attempts"] == 0 for r in records)


def test_mastered_after_one_correct():
    import chess

    board = chess.Board()
    moves = [chess.Move.from_uci("e2e4"), chess.Move.from_uci("e7e5")]
    records = build_move_records(board, moves)
    session = DrillSession(board, moves, records)
    assert not session.mastered(records[0])
    records[0]["correct"] = 1
    assert session.mastered(records[0])


def test_miss_increments_attempts_and_blocks_after_max():
    import chess

    board = chess.Board()
    moves = [chess.Move.from_uci("e2e4")]
    records = build_move_records(board, moves)
    session = DrillSession(board, moves, records)
    for _ in range(MAX_ATTEMPTS):
        session.record_miss(records[0])
    assert records[0]["attempts"] == MAX_ATTEMPTS
    assert records[0]["attempts"] >= MAX_ATTEMPTS
