# Cozy Sip Cafe

A text-based cafe game written in Python for INST326 (Section 0202). You play as the owner of a small cafe. Customers order drinks, you make each drink by typing its ingredients, and after closing each day you decide how to spend the money the cafe earned.

Group members: Fatimah Kamara, Miguel Lopez, Fernando Barrios, Olaoluwa Falaye

## Files in this repository

| File | Description |
|---|---|
| main.py | Partial, non-interactive demo: customers choose orders and the day's profit is printed. |
| demo.py | Playable version of the game. The player types the ingredients for each order. |
| menu.py | Defines Drink and Menu. A Drink stores its name, price, recipe and tags and checks whether the player made it correctly. A Menu holds every drink, lists the ones the cafe can currently offer, and recommends substitutes when an order cannot be made. |
| inventory.py | Keeps tracks of the current stock, catalog, & unlocked ingredients and their prices. |
| customer.py | Defines Customer (likes, dislikes, patience) and load_customers. Customers choose an order and receive a satisfaction score. |
| finance.py | Defines Finance, which records transactions and calculates daily profit. |
| cafe.py | Defines Cafe, which holds the inventory, menu, ledger, upgrades and current day. |
| data/customers.json | Customer data. |
| test_menu.py | Automated tests for menu.py, run with pytest. |
| tests/test_customer.py | Automated tests for customer.py, run with pytest. |
| contributions.csv | Record of which teammate wrote which function and which required techniques each one claims. |
| README.md | This file. |

## How to run the program

Requires Python 3. Install pytest to run the tests: `pip install pytest`

Launch the game from the repository root:
```
python demo.py
```

Run the tests from the repository root:
```
python -m pytest
```

**Walkthrough (one day):** three customers order one at a time. Type each drink's ingredients, separated by commas. A correct drink is paid for (satisfaction 80); a wrong drink shows what was missing or extra and is not paid for (satisfaction 30). Blank or unknown ingredients ask you to try again. The day ends by printing the profit.

Example: type `espresso, milk` for Jordan, `espresso, sugar` for Priya (wrong: "Extra: sugar"), and `tea, ice` for Sam. Final line: `Day 1 profit: $6.25`

**Core capabilities:** customers choose orders from their likes, dislikes and patience; recipes are checked; payment and satisfaction depend on accuracy; daily profit is tracked; invalid input is handled (all visible in `python demo.py`). Substitute recommendations are visible with `python menu.py`.

## Original algorithm: Menu.rank_substitutes (menu.py)

How it works:

1. It asks Menu.available_drinks for every drink whose ingredients are all unlocked.
2. It skips the drink that was ordered and any drink that is also out of stock (checked with Inventory.missing_ingredients).
3. It scores each remaining drink:
   - +2 for each tag it shares with the ordered drink
   - +1 for each of its tags the customer likes
   - -2 for each of its tags the customer dislikes
4. It drops any drink scoring 0 or less.
5. It sorts the rest with sorted() and a key function: highest score first, then the price closest to the original order, then alphabetical order.
6. It returns the top results as (drink, score) pairs.

Supporting functions: Menu.available_drinks (menu.py) and Inventory.missing_ingredients (inventory.py). The method does not change any game state.

**Worked example** (`python menu.py`): the cafe is out of milk, so a Latte (coffee, hot, milk) can't be made. The customer likes "sweet" and dislikes "iced". Mocha is skipped (needs milk). Chai scores 5 (shares hot, milk: +4; sweet: +1). Americano scores 4 (shares coffee, hot: +4). Iced Tea scores -2 (iced) and is dropped. Result: Chai, then Americano.

## Contribution record

See contributions.csv.


## Testing evidence

Automated tests: `test_menu.py` and `tests/test_customer.py`. Run with `python -m pytest`.

```
[============================= test session starts ==============================
platform darwin -- Python 3.14.2, pytest-9.1.1, pluggy-1.6.0
rootdir: /Users/o/Downloads/Cafe-main
collected 5 items                                                              

tests/test_customer.py .....                                             [100%]

============================== 5 passed in 0.01s =====================]
```

## Known limitations

- The game runs one day; spending money after closing, `Cafe.serve_order`, upgrades and furniture are not implemented.
- `rank_substitutes` is not yet called during gameplay (see `python menu.py`).
- Recipe checking compares ingredients, not amounts.
