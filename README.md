# Night Shift

What can an engineer add when an agent can read the ticket? This free field guide shows how to prepare several requests together, even across different projects. It explains how to find the decisions that need a person, leave ready work running and check what comes back.

[Read the guide](https://nanomader.github.io/night-shift-field-guide/) · [Play tic tac toe](https://nanomader.github.io/night-shift-field-guide/examples/tic-tac-toe/)

## Try a shift

Open a project you know and use the [first shift prompt](https://nanomader.github.io/night-shift-field-guide/#first-shift) with requests of your own. Choose local changes or name the repositories where the agent may open draft merge requests. It compares the plans and brings you the decisions the sources leave open. Once those are settled, it can build and test the ready changes while you’re away. The guide also includes a complete prompt for an order search experiment you can run in an empty folder with Python 3, and a smaller tic tac toe exercise.

The [database example](https://nanomader.github.io/night-shift-field-guide/#order-search) follows two requests about faster order searches and the cost of a new index during imports. The article includes the decision we tested, the measured results and a check for orders placed at midnight. To repeat the measurement from the repository root, run `python3 examples/order-search.py`. It generates its own data and uses SQLite in memory. Timings depend on the machine.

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
