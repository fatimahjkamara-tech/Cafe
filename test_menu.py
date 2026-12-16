"""Tests for menu.py. Run with: pytest test_menu.py"""

import json

import pytest

from menu import Drink, Menu


class FakeInventory:
    """Minimal stand-in for Inventory so menu.py can be tested alone."""

    def __init__(self, stock):
        self.stock = stock
        self.unlocked = set(stock)

    def missing_ingredients(self, drink):
        return {
            item: units - self.stock.get(item, 0)
            for item, units in drink.recipe.items()
            if self.stock.get(item, 0) < units
        }


class FakeCustomer:
    def __init__(self, likes=(), dislikes=()):
        self.likes = set(likes)
        self.dislikes = set(dislikes)


@pytest.fixture
def latte():
    return Drink("Latte", 4.50, {"espresso": 1, "milk": 2},
                 {"hot", "coffee", "milk"})


@pytest.fixture
def menu(latte):
    return Menu([
        latte,
        Drink("Americano", 3.50, {"espresso": 1, "water": 2},
              {"hot", "coffee"}),
        Drink("Mocha", 5.00, {"espresso": 1, "milk": 2, "chocolate": 1},
              {"hot", "coffee", "milk", "sweet"}),
        Drink("Iced Tea", 3.00, {"tea": 1, "ice": 2}, {"iced", "tea"}),
        Drink("Chai", 4.25, {"tea": 1, "oat milk": 2, "spice": 1},
              {"hot", "tea", "milk", "sweet"}),
    ])


@pytest.fixture
def no_milk():
    return FakeInventory({"espresso": 5, "milk": 0, "water": 9,
                          "chocolate": 3, "tea": 4, "ice": 6,
                          "oat milk": 4, "spice": 2})



def test_perfect_attempt_returns_two_empty_sets(latte):
    assert latte.compare_attempt(["espresso", "milk"]) == (set(), set())


def test_attempt_reports_missing_and_extra(latte):
    assert latte.compare_attempt(["espresso", "sugar"]) == ({"milk"}, {"sugar"})


def test_attempt_ignores_order_case_spaces_and_repeats(latte):
    attempt = [" Milk ", "ESPRESSO", "milk", ""]
    assert latte.compare_attempt(attempt) == (set(), set())


def test_empty_attempt_is_missing_everything(latte):
    assert latte.compare_attempt([]) == ({"espresso", "milk"}, set())


def test_str_shows_name_price_and_tags(latte):
    assert str(latte) == "Latte - $4.50 (coffee, hot, milk)"



def test_available_drinks_needs_every_ingredient_unlocked(menu):
    names = [d.name for d in menu.available_drinks({"espresso", "milk", "water"})]
    assert names == ["Americano", "Latte"]


def test_unlocking_an_ingredient_adds_a_drink(menu):
    unlocked = {"espresso", "milk", "water", "chocolate"}
    names = [d.name for d in menu.available_drinks(unlocked)]
    assert "Mocha" in names



def test_substitutes_are_ranked_best_first(menu, latte, no_milk):
    result = menu.rank_substitutes(latte, FakeCustomer(), no_milk)
    # Americano shares hot + coffee (4). Chai shares hot + milk (4).
    # Tie goes to the price closest to the latte's $4.50, which is Chai.
    assert [(d.name, s) for d, s in result] == [("Chai", 4), ("Americano", 4)]


def test_substitutes_skip_the_order_and_out_of_stock_drinks(menu, latte, no_milk):
    names = [d.name for d, _ in menu.rank_substitutes(latte, FakeCustomer(), no_milk)]
    assert "Latte" not in names
    assert "Mocha" not in names  # also needs milk


def test_customer_likes_and_dislikes_change_the_ranking(menu, latte, no_milk):
    customer = FakeCustomer(likes={"sweet"}, dislikes={"coffee"})
    result = menu.rank_substitutes(latte, customer, no_milk)
    # Chai: 4 + 1 like = 5. Americano: 4 - 2 dislike = 2.
    assert [(d.name, s) for d, s in result] == [("Chai", 5), ("Americano", 2)]


def test_drinks_scoring_zero_or_less_are_left_out(menu, latte, no_milk):
    names = [d.name for d, _ in menu.rank_substitutes(latte, FakeCustomer(), no_milk)]
    assert "Iced Tea" not in names  # shares no tags with a latte


def test_max_suggestions_limits_the_list(menu, latte, no_milk):
    result = menu.rank_substitutes(latte, FakeCustomer(), no_milk, max_suggestions=1)
    assert len(result) == 1


def test_returns_empty_list_when_nothing_can_be_made(menu, latte):
    empty = FakeInventory({"espresso": 0, "milk": 0})
    assert menu.rank_substitutes(latte, FakeCustomer(), empty) == []


def test_rank_substitutes_does_not_change_stock(menu, latte, no_milk):
    before = dict(no_milk.stock)
    menu.rank_substitutes(latte, FakeCustomer(), no_milk)
    assert no_milk.stock == before