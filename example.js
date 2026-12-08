"use strict";

const game = document.querySelector("#game-demo");
const board = game.querySelector("[data-board]");
const gameStatus = game.querySelector("[data-game-status]");
const newRound = game.querySelector("[data-new-round]");
const squareNames = [
  "Top left", "Top middle", "Top right",
  "Middle left", "Center", "Middle right",
  "Bottom left", "Bottom middle", "Bottom right"
];
const winningLines = [
  [0, 1, 2], [3, 4, 5], [6, 7, 8],
  [0, 3, 6], [1, 4, 7], [2, 5, 8],
  [0, 4, 8], [2, 4, 6]
];

const squares = squareNames.map((_, index) => {
  const square = document.createElement("button");
  square.type = "button";
  square.addEventListener("click", () => playSquare(index));
  board.append(square);
  return square;
});

let marks;
let turn;
let finished;

function showRound(message, winningSquares = []) {
  squares.forEach((square, index) => {
    const mark = marks[index];
    square.textContent = mark;
    square.dataset.mark = mark;
    square.classList.toggle("winning-square", winningSquares.includes(index));
    square.setAttribute("aria-label", `${squareNames[index]}, ${mark || "empty"}`);
    square.setAttribute("aria-disabled", String(finished || Boolean(mark)));
  });
  gameStatus.textContent = message;
}

function startRound() {
  marks = Array(9).fill("");
  turn = "X";
  finished = false;
  showRound("X to move.");
}

function playSquare(index) {
  if (finished || marks[index]) return;
  marks[index] = turn;
  const wins = winningLines.filter(line => line.every(position => marks[position] === turn));
  if (wins.length) {
    finished = true;
    showRound(`${turn} wins.`, wins.flat());
  } else if (marks.every(Boolean)) {
    finished = true;
    showRound("Draw. The board is full.");
  } else {
    turn = turn === "X" ? "O" : "X";
    showRound(`${turn} to move.`);
  }
}

newRound.addEventListener("click", startRound);
startRound();
game.hidden = false;
