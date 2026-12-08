# Project notes

This fictional project models the ordering website for one pizza shop in London. The four tickets are in `tickets.md`. The exercises use Python 3.8 or later and its standard library.

## Repository

The website calls the functions in `shop.py`. Work on these functions and their tests. Menu text and kitchen slips are plain text. Adding an order to `paid_orders` stands for a successful payment. Each entry is an order the kitchen has promised to make.

Run the existing tests from this folder with `python3 -m unittest -v`.

## Confluence · Kitchen handbook · Order changes

Once an order is paid, the kitchen uses the items recorded on that order. Changing the menu later must leave paid orders and their slips intact.

## Slack · Friday dinner · 19:12

Sam, who works at the counter, posted this message.

> A customer put a cheese pizza and a mushroom pizza in their basket. We ran out of mushroom pizza before they paid. Their open basket still went through with both. I had to phone them.

Sam reported what happened. The shop owner decides what customers should see when the service changes.
