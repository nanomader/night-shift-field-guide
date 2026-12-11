# Tic tac toe

Play the [reference game](https://nanomader.github.io/night-shift-field-guide/examples/tic-tac-toe/) or open this folder’s `index.html` in a browser from a local checkout. The board and the example embedded in the guide use the same JavaScript.

To build your own version, open an empty folder in your coding agent and paste the [game prompt](https://nanomader.github.io/night-shift-field-guide/#prepare-prompt). Answer its questions in the same chat. The agent uses your decisions to build and test the game.

Compare your game with our [decisions](contract.md) and the 2 tasks for [taking turns](slices/batch01_turns/01_board.md) and [ending a round](slices/batch02_finish/02_result.md). Try the win and draw from the second task in both games.

## Optional coordinator run

The local exercise above works without a remote repository. Night Shift Coordinator has a different execution path. It reads prepared Markdown files on fetched `origin/main` and runs each slice in its own Git worktree. Its standard worker uses Codex, GitHub pull requests and review, and can merge when the repository permits it.

For an experiment in a disposable repository where that workflow is explicitly authorized, place `contract.md` and `slices/` at the repository root and make them available on `origin/main`. With Git, the coordinator, a Codex CLI with App Server support and GitHub review and merge access configured, run the command from that root.

```sh
nsc run slices/ --schedule wave-dirs
```

Each numbered directory contains one slice. The next directory waits for verified merges from the previous directory on `origin/main`. A local folder run or a change merely ready for review cannot unlock that next coordinator wave. [Coordinator setup and execution contract](https://github.com/nanomader/night-shift-coordinator/blob/619fc42daaf9745de6df27719a5df46d4dea60e6/README.md)
