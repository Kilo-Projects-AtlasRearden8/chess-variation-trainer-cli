import json
import os


class Storage:
    def __init__(self, path):
        self.path = path

    def load(self):
        if not os.path.exists(self.path):
            return {"version": 1, "entries": {}}
        with open(self.path, "r", encoding="utf-8") as handle:
            return json.load(handle)

    def save(self, data):
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)

    @staticmethod
    def key(pgn_path, game_index):
        return f"{os.path.abspath(pgn_path)}:{game_index}"

    def get_or_create(self, pgn_path, game_index, records):
        data = self.load()
        entries = data.setdefault("entries", {})
        key = self.key(pgn_path, game_index)
        entry = entries.get(key)
        if entry is None or len(entry.get("moves", [])) != len(records):
            entry = {"moves": records}
            entries[key] = entry
        return entry

    def put(self, pgn_path, game_index, records):
        data = self.load()
        entries = data.setdefault("entries", {})
        entries[self.key(pgn_path, game_index)] = {"moves": records}
        self.save(data)

    def reset(self):
        self.save({"version": 1, "entries": {}})
