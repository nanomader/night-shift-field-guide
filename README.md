# Night Shift

What can an engineer add when an agent can read the ticket? This free field guide shows how to prepare several tasks together, even across different projects. Start with your team’s backlog or your own project notes, settle the decisions that need a person and leave ready work running. When you return, review what the agent did and how it checked the result.

[Read the guide](https://nanomader.github.io/night-shift-field-guide/) · [Play tic tac toe](https://nanomader.github.io/night-shift-field-guide/examples/tic-tac-toe/)

## Try a shift

Open a project you know and use the [first shift prompt](https://nanomader.github.io/night-shift-field-guide/#first-shift) with a few things you want to build, fix or try. Choose local changes or name the repositories where the agent may open draft pull requests. It compares the tasks and shows you one briefing. It can then build and test ready changes while tasks that need a decision wait. To review the whole batch first, add “Wait for my reply before editing.” To try the workflow in an empty folder, use the [optional tic tac toe exercise](https://nanomader.github.io/night-shift-field-guide/#family-game).

The [separate SQLite exercise](https://nanomader.github.io/night-shift-field-guide/examples/order-search.html) follows 2 requests about faster order searches and the cost of a new index during imports. It includes a complete practice prompt, the measured results and a check for orders placed at midnight. Open `examples/order-search.html` in a browser to read it offline. To repeat the measurement from the repository root, run `python3 examples/order-search.py`. It generates its own data and uses SQLite in memory. Timings depend on the machine.

## Run the reference on your computer

Open the root `index.html` in a browser. The guide and game also work offline. To use localhost, run this from the repository root with Python 3 installed.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/` for the guide or `http://127.0.0.1:8000/examples/tic-tac-toe/` for the game. Press Ctrl + C in the terminal to stop the server.

## Publishing

GitHub Pages serves the root of `main`. Edit the root `index.html` to update the article or its prompts. Both boards use `example.js` and share the site’s styles in `guide.css`. The site uses local fonts and static files.

## License

The [MIT License](LICENSE) covers the original work in this repository, including the article, prompts, illustrations and code. You may copy, translate, change and redistribute it, including commercially. Keep the copyright and license notice with copies or substantial portions.

The bundled fonts have their own SIL Open Font License notices for [DM Sans](assets/dm-sans-license.txt) and [Instrument Serif](assets/instrument-serif-license.txt). Material quoted from other authors belongs to its respective rights holders.
