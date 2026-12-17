# You vs your AI

Play chess against Claude on a real board. You drag the pieces. Claude gets the position as text and answers with a move.

It's fun to crush Claude at chess. It won our first game and lost the second, after it forgot to take back a knight.

![The board after 3...Bd7, with Claude's remark, the move list and the game controls beside it](screenshot.png)

## Play

You need a Claude account. This page runs as a claude.ai artifact, so there is no API key and nothing to install. Claude's moves count against your own Claude usage.

Start a chat on claude.ai and paste this:

> Clone https://github.com/Greg-Boggs/you-vs-your-ai and follow its CLAUDE.md. I want to play chess against you.

Claude sets up the board. Make a move, and allow the page to use Claude when it asks.

When a game ends, go back to the chat and ask about it. Try "why did you put the rook there on move 26?" Claude reads the saved game and its own reasoning, then checks the move with Stockfish.

Opening `index.html` from your disk shows the board, but Claude can't answer there. The calls to Claude only work on claude.ai.

## How it works

On each turn the page sends Claude the position (FEN) and the moves so far. Claude replies with a short remark and a move. [chess.js](https://github.com/jhlywa/chess.js) checks the move before the page plays it.

Claude remembers nothing between turns. It gets three tries at a legal move, then you can ask it again. Tick "Give Claude the legal moves" if you want to help it.

Open "What Claude saw and said" to read every prompt and reply, including the illegal moves. That panel is the best part. You can watch it talk itself into a blunder.

Your games are saved privately for your account. "Copy PGN" lets you take a game to an analysis board.

## Files

- `CLAUDE.md` tells your Claude how to set up the board, play and go over games.
- `index.html` is the whole app.
- `chess.js` is chess.js 0.13.4, changed only to load as a plain script.
- `pieces.css` holds the piece drawings.
- `analyze.py` scores a saved game with Stockfish.

## Credits

Thank you to the people whose work this is built on.

- **Piece drawings** are by [Colin M.L. Burnett](https://en.wikipedia.org/wiki/User:Cburnett), [GPL v2 or later](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html).
- **The piece stylesheet** comes from [chessground](https://github.com/lichess-org/chessground) 9.2.1 by Thibault Duplessis and the Lichess team, GPL v3 or later. `pieces.css` is a modified version of its `chessground.cburnett.css`. On 2026-12-16 we renamed the selectors and replaced the header comment.
- **The chess rules** come from [chess.js](https://github.com/jhlywa/chess.js) 0.13.4 by Jeff Hlywa, BSD-2-Clause. On 2026-12-16 we changed it to load as a plain script and put its license at the top of the file.

## License

Copyright (C) 2026 Greg Boggs. This project is released as a whole under the GNU General Public License v3. See `LICENSE`.
