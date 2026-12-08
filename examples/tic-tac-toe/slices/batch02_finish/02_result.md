# Finish and restart a round

Start after the board and turns from the first slice work. Read `contract.md`. Add wins across rows, columns and diagonals, a draw, and a New round control. A winning move ends the round even if it fills the last square. Preserve the turn behavior from the first slice.

Check a win by playing top left, middle left, top middle, center, top right. X wins. Select another empty square. It must stay empty. Start a new round and check that all nine squares are empty, with X to move.

Check a draw using squares numbered from 1 to 9, left to right, top to bottom. Play 1, 2, 3, 5, 4, 6, 8, 7, 9. Also check a full board whose ninth move wins by playing 1, 3, 2, 4, 7, 6, 9, 8, 5. That round must end as an X win. Return the checks, outcomes and gaps.
