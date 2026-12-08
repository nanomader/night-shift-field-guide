# Night Shift

What can an engineer add when an agent can read the ticket? This free field guide shows how to gather the decisions that need a person, prepare work an agent can do while you are away and check what it brings back.

[Read the guide](https://nanomader.github.io/night-shift-field-guide/) · [Play tic tac toe](https://nanomader.github.io/night-shift-field-guide/examples/tic-tac-toe/)

## Try a shift

Open an empty folder in your coding agent and paste the [tic tac toe prompt](https://nanomader.github.io/night-shift-field-guide/#first-shift). Answer its questions in the same chat. The agent builds and tests the game. Try the moves in the guide to check its work.

The [workplace example](https://nanomader.github.io/night-shift-field-guide/#handoff) follows three tickets about order searches, a proposed database index and slow imports. The article includes the team's decision, the measured results and a check for orders placed at midnight. To repeat the measurement from the repository root, run `python3 examples/order-search.py`. It generates its own data and uses SQLite in memory. Timings depend on the machine.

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
