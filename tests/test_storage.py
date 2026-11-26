import os

from chess_trainer.storage import Storage


def test_storage_round_trip(tmp_path):
    path = os.path.join(str(tmp_path), "progress.json")
    storage = Storage(path)
    records = [
        {"san": "e4", "correct": 1, "incorrect": 0, "attempts": 1},
        {"san": "c5", "correct": 0, "incorrect": 2, "attempts": 2},
    ]
    storage.put("games/sample.pgn", 0, records)
    data = storage.load()
    key = f"{os.path.abspath('games/sample.pgn')}:0"
    assert data["entries"][key]["moves"] == records


def test_get_or_create_keeps_existing_stats(tmp_path):
    path = os.path.join(str(tmp_path), "progress.json")
    storage = Storage(path)
    records = [
        {"san": "e4", "correct": 1, "incorrect": 0, "attempts": 1},
    ]
    first = storage.get_or_create("games/sample.pgn", 0, records)
    assert first["moves"][0]["correct"] == 1
    second = storage.get_or_create("games/sample.pgn", 0, records)
    assert second["moves"][0]["correct"] == 1


def test_reset_clears_entries(tmp_path):
    path = os.path.join(str(tmp_path), "progress.json")
    storage = Storage(path)
    storage.put("games/sample.pgn", 0, [{"san": "e4", "correct": 1, "incorrect": 0, "attempts": 1}])
    storage.reset()
    assert storage.load() == {"version": 1, "entries": {}}
