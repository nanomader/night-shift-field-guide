# Tic tac toe

Play the [reference game](https://nanomader.github.io/night-shift-field-guide/examples/tic-tac-toe/) or open this folder’s `index.html` in a browser from a local checkout. The board and the example embedded in the guide use the same JavaScript.

Use the [briefing in the guide](https://nanomader.github.io/night-shift-field-guide/#first-shift) to turn your choices into a build prompt you can take to a fresh chat. To build the version with two people sharing one device, paste the guide’s example build prompt into a coding agent with an empty game folder.

Once you have a plan, compare it with our [decisions](contract.md), the [board and turns ticket](slices/batch01_turns/01_board.md) and the [endings ticket](slices/batch02_finish/02_result.md). Try the win and draw in the second ticket in both games.

## Optional coordinator run

The local exercise above works without a remote repository. Night Shift Coordinator has a different execution path. It reads prepared Markdown files on fetched `origin/main` and runs each slice in its own Git worktree. Its standard worker uses Codex, GitHub pull requests and review, and can merge when the repository permits it.

For an experiment in a disposable repository where that workflow is explicitly authorized, place `contract.md` and `slices/` at the repository root and make them available on `origin/main`. With Git, the coordinator, a Codex CLI with App Server support and GitHub review and merge access configured, run the command from that root.

```sh
nsc run slices/ --schedule wave-dirs
```

Each numbered directory contains one slice. The next directory waits for verified merges from the previous directory on `origin/main`. A local folder run or a change merely ready for review cannot unlock that next coordinator wave. [Coordinator setup and execution contract](https://github.com/nanomader/night-shift-coordinator/blob/619fc42daaf9745de6df27719a5df46d4dea60e6/README.md)
