"""Reproduce the order search comparison in the Night Shift field guide."""

import sqlite3
from contextlib import closing
from datetime import date, timedelta
from statistics import median
from time import perf_counter


DAY = 86_400
FIRST_DATE = date(2025, 1, 1)
START = (FIRST_DATE - date(1970, 1, 1)).days * DAY
INSERT = "INSERT INTO orders (id, placed_at) VALUES (?, ?)"
BY_DATE = "SELECT id FROM orders WHERE date(placed_at, 'unixepoch') = ? ORDER BY id"
BY_RANGE = "SELECT id FROM orders WHERE placed_at >= ? AND placed_at < ? ORDER BY id"


def orders(first, count):
    rows = []
    for i in range(first, first + count):
        day = (i * 17) % 365
        second = (i * 7919) % DAY
        if i < 365:
            second = 0
        elif i < 730:
            second = DAY - 1
        rows.append((i + 1, START + day * DAY + second))
    return rows


def measure_search(db, query, searches, expected_ids):
    for search in searches:
        db.execute(query, search).fetchall()
    start = perf_counter()
    results = [db.execute(query, search).fetchall() for search in searches]
    search_ms = (perf_counter() - start) * 1000
    assert results == expected_ids, "A search returned different order IDs"
    return search_ms


def measure_import(baseline, new_orders):
    with closing(sqlite3.connect(":memory:")) as db:
        baseline.backup(db)
        start = perf_counter()
        with db:
            db.executemany(INSERT, new_orders)
        import_ms = (perf_counter() - start) * 1000
        assert db.execute("SELECT COUNT(*) FROM orders").fetchone() == (110_000,)
        return import_ms


def main():
    existing = orders(0, 100_000)
    incoming = orders(len(existing), 10_000)
    days = [11 * i for i in range(30)]
    dates = [((FIRST_DATE + timedelta(days=d)).isoformat(),) for d in days]
    ranges = [(START + d * DAY, START + (d + 1) * DAY) for d in days]
    expected_ids = [[(i,) for i, t in existing if low <= t < high] for low, high in ranges]
    with closing(sqlite3.connect(":memory:")) as baseline, closing(sqlite3.connect(":memory:")) as indexed:
        baseline.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, placed_at INTEGER NOT NULL)")
        baseline.executemany(INSERT, existing)
        baseline.execute("CREATE INDEX orders_by_time ON orders(placed_at)")
        baseline.commit()
        baseline.backup(indexed)
        indexed.execute("CREATE INDEX orders_by_day ON orders(date(placed_at, 'unixepoch'))")
        variants = [
            ("Current query", baseline, BY_DATE, dates),
            ("Extra date index", indexed, BY_DATE, dates),
            ("Time range with existing index", baseline, BY_RANGE, ranges),
        ]
        searches = {name: [] for name, *_ in variants}
        imports = {baseline: [], indexed: []}
        for trial in range(9):
            offset = trial % len(variants)
            for name, db, query, params in variants[offset:] + variants[:offset]:
                searches[name].append(measure_search(db, query, params, expected_ids))
            for db in ((baseline, indexed) if trial % 2 == 0 else (indexed, baseline)):
                imports[db].append(measure_import(db, incoming))

    print(f"SQLite {sqlite3.sqlite_version}. All 30 searches matched the expected order IDs.")
    print("Median of 9 runs in memory. Imports measured separately for each set of indexes.")
    print(f"{'Version':32} {'30 searches':>12} {'10,000 inserts':>15}")
    for name, db, *_ in variants:
        print(f"{name:32} {median(searches[name]):12.2f} {median(imports[db]):15.2f}")


if __name__ == "__main__":
    main()
