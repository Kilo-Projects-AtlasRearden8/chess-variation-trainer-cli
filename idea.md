Problem: Chess players who study opening variations from PGN files have no simple CLI tool to drill themselves on correct moves. A player can read the variation on screen, but cannot test recall, track which moves they keep missing, or repeat missed moves until learned. Example: a club player studying the Sicilian Najdorf must manually flip through PGN lines and trust their own memory instead of being quizzed.
Who: Club-level chess players and self-taught beginners who study openings via PGN files on their own machines.
Today: They open PGN files in a viewer or text editor and read variations passively; there is no active-recall drill, no correctness tracking, and no repetition of missed moves, so retention is poor.
Alternatives: Chessable (spaced repetition drills but paid, web-only, no local PGN import) and Lichess/PGN viewers (browse variations but no drill or miss-tracking).
Why this wins: A free local-first Python CLI that drills opening variations from any PGN file, validates moves against the PGN line, tracks correct moves, and repeats missed moves until mastered—all with local JSON storage and no account required.
VERDICT: BUILD
