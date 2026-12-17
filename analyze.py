#!/usr/bin/env python3
"""Score the moves of a saved game with Stockfish. Scores are in pawns, plus means White is ahead."""
import argparse, glob, json, os, sys
import chess, chess.engine

HERE = os.path.dirname(os.path.abspath(__file__))

def games(path):
    text = open(path, encoding="utf-8").read()
    try:
        found = [json.loads(text)]
    except ValueError:
        found = []
        for line in text.splitlines():
            if "{" in line:
                try:
                    found.append(json.JSONDecoder().raw_decode(line[line.index("{"):])[0])
                except ValueError:
                    pass
    found = [g.get("data", g) for g in found if isinstance(g, dict)]
    return [g for g in found if g.get("moves")]

def engine_command(path):
    if path:
        return [path]
    for base in (os.getcwd(), HERE):
        hit = glob.glob(os.path.join(base, "node_modules/stockfish/bin/stockfish-*-lite-single.js"))
        if hit:
            return ["node", sorted(hit)[-1]]
    sys.exit("No engine found. Run `npm install stockfish`, or pass --engine.")

def show(score):
    s = score.white()
    return f"mate {s.mate():+d}" if s.is_mate() else f"{s.score() / 100:+.1f}"

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("game")
p.add_argument("--from", dest="first", type=int, default=1, help="first move number")
p.add_argument("--to", dest="last", type=int, default=999, help="last move number")
p.add_argument("--depth", type=int, default=16)
p.add_argument("--engine", help="path to a native Stockfish")
a = p.parse_args()

found = games(a.game)
if not found:
    sys.exit("No saved game in that file.")
game = max(found, key=lambda g: g.get("started", 0))
tries = {}
for t in game.get("log", []):
    if not t["legal"]:
        tries.setdefault(t["ply"], []).append(t["move"] or "no move")

board, limit = chess.Board(), chess.engine.Limit(depth=a.depth)
print(f"{'move':<14}{'score':>9}  {'engine preferred':<18}notes")
with chess.engine.SimpleEngine.popen_uci(engine_command(a.engine), timeout=60) as sf:
    for ply, san in enumerate(game["moves"]):
        n, move = ply // 2 + 1, board.parse_san(san)
        if a.first <= n <= a.last:
            best = sf.analyse(board, limit)
            mine = sf.analyse(board, limit, root_moves=[move])
            lost = best["score"].relative.score(mate_score=10000) - mine["score"].relative.score(mate_score=10000)
            notes = []
            if lost >= 150:
                notes.append("BLUNDER")
            if ply in tries:
                notes.append("illegal tries: " + ", ".join(tries[ply]))
            name = f"{n}{'.' if ply % 2 == 0 else '...'}{san}"
            print(f"{name:<14}{show(mine['score']):>9}  {board.san(best['pv'][0]):<18}{'; '.join(notes)}")
        board.push(move)
print("Result:", game.get("result") or board.result())
