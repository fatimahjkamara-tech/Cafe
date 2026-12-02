"""
main.py
-------
Entry point for Cozy Sip Cafe.

Status: PARTIAL. This wires together the pieces that currently exist
(Customer, Finance, Drink, Cafe's __init__) into a tiny one-day demo. It
does NOT run real gameplay yet, because two pieces it depends on aren't
built:

  - Inventory is empty, so there's no actual ingredient checking or
    consumption. Every order below is just assumed to succeed.
  - The Menu class doesn't exist yet (only Drink does), so there's no
    real drink catalog or substitute recommendation. build_demo_menu()
    below hand-builds a plain list of Drink objects as a stand-in.

Once Inventory and Menu exist, this file should change to:
  - build Cafe with a real Inventory and Menu, not the placeholders below
  - call cafe.serve_order(...) instead of the manual steps in run_demo_day()
"""

from customer import load_customers
from finance import Finance
from menu import Drink
from cafe import Cafe


def build_demo_menu():
    """Hand-built drink list, standing in for Menu until it exists."""
    return [
        Drink("Latte", 3.50, {"espresso": 2, "milk": 1}, {"hot", "milk"}),
        Drink("Espresso", 2.50, {"espresso": 2}, {"hot", "strong"}),
        Drink("Iced Tea", 2.75, {"tea": 1, "ice": 1}, {"cold"}),
    ]


def run_demo_day():
    customers = load_customers("data/customers.json")
    drinks = build_demo_menu()
    finance = Finance()

    # Cafe needs a real Inventory and Menu eventually; for now we pass
    # placeholders since those classes aren't built yet.
    cafe = Cafe(inventory=None, menu=None, ledger=finance, upgrades={})

    print(f"--- Day {cafe.day} ---")
    for customer in customers:
        order = customer.choose_order(drinks)
        if order is None:
            print(f"{customer.name}: nothing available to order.")
            continue

        # No Inventory yet, so we can't actually check/consume
        # ingredients -- every order is assumed to succeed for this demo.
        correct_order = True
        satisfaction = customer.calculate_satisfaction(correct_order)
        finance.transactions.append(
            (cafe.day, f"{customer.name} - {order.name}", order.price)
        )

        print(
            f"{customer.name} ordered {order.name} (${order.price:.2f}) "
            f"- satisfaction: {satisfaction}"
        )

    print(f"Day {cafe.day} profit: ${finance.calculate_daily_profit(cafe.day):.2f}")


if __name__ == "__main__":
    run_demo_day()
