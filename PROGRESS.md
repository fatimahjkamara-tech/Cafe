# Progress

## Done

- **`customer.py`** (Olaoluwa) — `calculate_satisfaction`, `choose_order`,
  `load_customers` all implemented and tested (`tests/test_customer.py`,
  5 tests passing).
- **`finance.py`** (Fernando) — `calculate_daily_profit` implemented and
  manually verified. `record_sale`, `spend`, `daily_summary` not started.
- **`menu.py`** (Miguel) — `Drink` class done (`compare_attempt`,
  `__str__`). The `Menu` class itself, and `rank_substitutes` (the
  project's required original algorithm), are not started.
- **`cafe.py`** — `__init__` fixed (was a syntax error: unindented body,
  and silently dropped the `equipment`/`furniture` arguments instead of
  using them) and verified working. `upgrade_equipment` (Fatimah),
  `serve_order`, `comfort_score`, `buy_furniture`, `is_complete` not
  started.
- **`main.py`** — new. A partial demo entry point (`run_demo_day()`) that
  wires together everything that currently exists: loads customers,
  builds a hand-written list of `Drink`s (standing in for `Menu`, which
  doesn't exist yet), has each customer `choose_order`, scores
  satisfaction, and logs a transaction. Run with:
  ```
  python3 main.py
  ```
  This is **not** real gameplay — there's no `Inventory`, so every order
  is just assumed to succeed, and there's no real `Menu`/substitution
  logic. It exists so there's something end-to-end runnable today, and so
  it's obvious exactly where `Inventory`/`Menu` need to plug in once
  they're built.

## Not started

- **`inventory.py`** (Fatimah) — completely empty. Nothing works without
  this; it's what an eventual `serve_order` would check before making a
  drink.
- **`menu.py`**'s `Menu` class + `rank_substitutes` (Miguel) — this is the
  team's required original algorithm, so it needs to be Miguel's own
  design, not generated.
- **`finance.py`**'s `record_sale` / `spend` / `daily_summary` (Fernando).
- **`cafe.py`**'s `upgrade_equipment` (Fatimah), and `serve_order` /
  `comfort_score` / `buy_furniture` / `is_complete` (unassigned/shared —
  these can't really be written until `Inventory` and `Menu` exist to
  call into).
- Tests for `finance.py`, and for whatever lands in `menu.py`/
  `inventory.py`.
- `data/drinks.json` / `data/ingredients.json` (needed once `Menu`/
  `Inventory` are real).

**Blocker:** `Inventory` and `Menu` are the real bottleneck right now —
`main.py` can't become an actual game loop, and `Cafe.serve_order` can't
be written at all, until those two exist.
