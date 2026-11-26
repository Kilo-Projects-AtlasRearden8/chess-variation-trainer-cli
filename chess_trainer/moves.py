import chess

MAX_ATTEMPTS = 3
MASTERED_AFTER = 1


def build_move_records(board, moves):
    records = []
    temp = board.copy()
    for move in moves:
        records.append({
            "san": temp.san(move),
            "correct": 0,
            "incorrect": 0,
            "attempts": 0,
        })
        temp.push(move)
    return records


def validate_san(board, text, expected_move):
    try:
        move = board.parse_san(text.strip())
    except ValueError:
        return False, None
    return move == expected_move, board.san(move)


class DrillSession:
    def __init__(self, board, moves, records):
        self.start_board = board
        self.moves = moves
        self.records = records
        self.asked = 0
        self.correct = 0
        self.incorrect = 0

    def board_at(self, index):
        temp = self.start_board.copy()
        for move in self.moves[:index]:
            temp.push(move)
        return temp

    def mastered(self, record):
        return record["correct"] >= MASTERED_AFTER

    def pending_indices(self):
        return [
            index
            for index, record in enumerate(self.records)
            if not self.mastered(record) and record["attempts"] < MAX_ATTEMPTS
        ]

    def run(self):
        pending = self.pending_indices()
        while pending:
            index = pending.pop(0)
            record = self.records[index]
            expected = self.moves[index]
            board = self.board_at(index)
            print(board)
            print(f"Move {index + 1}/{len(self.moves)}. Your move (SAN): ", end="")
            try:
                text = input()
            except EOFError:
                print()
                return
            if text is None:
                return
            text = text.strip()
            if text.lower() in ("q", "quit", "exit"):
                return
            if text.lower() in ("h", "hint"):
                print(f"Hint: {record['san']}")
                self.incorrect += 1
                record["incorrect"] += 1
                # Hints never lock a move out; always give another chance.
                if not self.mastered(record):
                    pending.append(index)
                continue
            ok, san = validate_san(board, text, expected)
            self.asked += 1
            if ok:
                self.correct += 1
                record["correct"] += 1
                print(f"Correct! ({record['san']})")
            else:
                self.incorrect += 1
                record["incorrect"] += 1
                record["attempts"] += 1
                if san:
                    print(f"Not a legal move here: {text}")
                else:
                    print(f"Not quite. Expected: {record['san']}")
                if record["attempts"] < MAX_ATTEMPTS and not self.mastered(record):
                    pending.append(index)

    def record_miss(self, record):
        self.asked += 1
        self.incorrect += 1
        record["incorrect"] += 1
        record["attempts"] += 1

    def summary(self):
        total = len(self.records)
        done = sum(1 for record in self.records if self.mastered(record))
        print("---")
        print(f"Session: {self.correct} correct, {self.incorrect} incorrect")
        print(f"Progress: {done}/{total} moves known for this game")
        still = [
            (index + 1, record["san"])
            for index, record in enumerate(self.records)
            if not self.mastered(record)
        ]
        if still:
            print("Keep working on: " + ", ".join(f"{n}. {s}" for n, s in still))
