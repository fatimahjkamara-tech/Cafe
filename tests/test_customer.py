"""
Tests for Customer.choose_order and load_customers().
Run with: pytest tests/test_customer.py -v
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from customer import Customer, load_customers
from menu import Drink


def make_drinks():
    sweet_latte = Drink("Sweet Latte", 3.75, {"espresso": 1, "milk": 1, "sugar": 1}, {"hot", "milk", "sweet"})
    espresso = Drink("Espresso", 2.50, {"espresso": 2}, {"hot", "strong"})
    iced_tea = Drink("Iced Tea", 2.75, {"tea": 1, "ice": 1}, {"cold"})
    return [sweet_latte, espresso, iced_tea]


def test_choose_order_picks_best_liked_match():
    drinks = make_drinks()
    customer = Customer("Jordan", likes={"sweet", "milk"}, dislikes={"strong"}, patience=4)
    chosen = customer.choose_order(drinks)
    assert chosen.name == "Sweet Latte"


def test_choose_order_low_patience_excludes_disliked_tags():
    drinks = make_drinks()
    # Priya is strict (patience 2) and dislikes "strong" -- Espresso should
    # be excluded entirely, not just scored lower.
    customer = Customer("Priya", likes={"hot"}, dislikes={"strong"}, patience=2)
    chosen = customer.choose_order(drinks)
    assert chosen.name != "Espresso"


def test_choose_order_returns_none_for_empty_menu():
    customer = Customer("Sam", likes={"cold"}, patience=5)
    assert customer.choose_order([]) is None


def test_choose_order_orders_something_even_with_no_preference_match():
    drinks = make_drinks()
    customer = Customer("NewPerson")  # no likes/dislikes set at all
    chosen = customer.choose_order(drinks)
    assert chosen is not None


def test_load_customers_builds_customer_objects_from_file():
    path = os.path.join(os.path.dirname(__file__), "..", "data", "customers.json")
    customers = load_customers(path)

    assert len(customers) == 3
    names = {c.name for c in customers}
    assert names == {"Jordan", "Priya", "Sam"}

    jordan = next(c for c in customers if c.name == "Jordan")
    assert jordan.likes == {"sweet", "milk"}
    assert jordan.dislikes == {"strong"}
    assert jordan.patience == 4
