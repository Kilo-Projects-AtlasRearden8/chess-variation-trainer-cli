from chess_trainer.pgn import load_games, mainline_sans


def test_loads_sample_game():
    games = load_games("tests/fixtures/sample.pgn")
    assert len(games) == 1


def test_mainline_sans_match_sicilian_najdorf():
    games = load_games("tests/fixtures/sample.pgn")
    assert mainline_sans(games[0]) == [
        "e4", "c5", "Nf3", "d6", "d4", "cxd4", "Nxd4", "Nf6", "Nc3", "a6",
    ]
