"""
demo.py
-------
Interactive one-day demo for Cozy Sip Cafe (presentation build).

Uses only pieces that already exist: load_customers, Customer.choose_order,
Customer.calculate_satisfaction, Drink.compare_attempt, Finance, Cafe.

Player decision: type the ingredients for each customer's order.
Consequence: a correct drink is paid for and scores 80 satisfaction;
a wrong drink shows what was missing/extra, scores 30, and is not paid for.

Not implemented yet: Inventory (no stock checks), upgrades.

Attribution: generated with Claude (an AI assistant) to connect existing
team functions for the Dec 10 presentation demo. Not claimed as any team
member's individual work.
"""

from customer import load_customers
from finance import Finance
from menu import Drink, Menu
from cafe import Cafe


def build_demo_menu():
    """Builds the cafe's Menu with the three demo drinks."""
    return Menu([
        Drink("Latte", 3.50, {"espresso": 2, "milk": 1}, {"hot", "milk"}),
        Drink("Espresso", 2.50, {"espresso": 2}, {"hot", "strong"}),
        Drink("Iced Tea", 2.75, {"tea": 1, "ice": 1}, {"cold"}),
    ])


def ask_for_ingredients(ingredients):
    """Asks until the player enters at least one known ingredient."""
    while True:
        typed = input("  Your ingredients (comma-separated): ")
        attempt = [item.strip().lower() for item in typed.split(",") if item.strip()]
        unknown = [item for item in attempt if item not in ingredients]
        if not attempt:
            print("  Please type at least one ingredient.")
        elif unknown:
            print(f"  Unknown ingredient(s): {', '.join(unknown)}. Try again.")
        else:
            return attempt


def run_demo_day():
    customers = load_customers("data/customers.json")
    menu = build_demo_menu()
    ingredients = {"espresso", "milk", "tea", "ice", "sugar"}
    drinks = menu.available_drinks(ingredients)
    finance = Finance()
    cafe = Cafe(inventory=None, menu=menu, ledger=finance, upgrades={})

    print(f"=== Cozy Sip Cafe - Day {cafe.day} ===")
    print(f"Ingredients: {', '.join(sorted(ingredients))}\n")

    for customer in customers:
        order = customer.choose_order(drinks)
        if order is None:
            print(f"{customer.name}: nothing available to order.\n")
            continue

        print(f"{customer.name} (likes: {', '.join(sorted(customer.likes)) or 'anything'}) "
              f"orders: {order.name}")
        attempt = ask_for_ingredients(ingredients)

        missing, extra = order.compare_attempt(attempt)
        correct = not missing and not extra
        satisfaction = customer.calculate_satisfaction(correct)

        if correct:
            finance.transactions.append(
                (cafe.day, f"{customer.name} - {order.name}", order.price)
            )
            print(f"  Perfect! {customer.name} pays ${order.price:.2f}.")
        else:
            if missing:
                print(f"  Missing: {', '.join(sorted(missing))}")
            if extra:
                print(f"  Extra:   {', '.join(sorted(extra))}")
            print(f"  Wrong drink - {customer.name} won't pay.")
        print(f"  Satisfaction: {satisfaction}/100\n")

    print(f"Day {cafe.day} profit: ${finance.calculate_daily_profit(cafe.day):.2f}")


if __name__ == "__main__":
    run_demo_day()
