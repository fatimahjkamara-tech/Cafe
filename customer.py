"""Customer module for Cozy Sip Cafe.

Holds the Customer class (who the player is serving) and load_customers(),
a free function that builds a list of Customer objects from a data file.
"""

import json


class Customer:
    def __init__(self, name, likes=None, dislikes=None, patience=3):
        """
        name:     the customer's name.
        likes:    drink tags this customer prefers (e.g. {"sweet", "cold"}).
        dislikes: drink tags this customer wants to avoid.
        patience: 1-5. Lower patience customers are pickier -- see
                  choose_order below.
        """
        self.name = name
        self.likes = set(likes) if likes else set()
        self.dislikes = set(dislikes) if dislikes else set()
        self.patience = patience

    def calculate_satisfaction(self, correct_order, upgrade_bonus=0):
        if correct_order:
            satisfaction = 80
        else:
            satisfaction = 30

        satisfaction += upgrade_bonus

        return min(satisfaction, 100)

    def choose_order(self, available_drinks):
        """
        Picks a drink from available_drinks (a list of Drink objects, e.g.
        from Menu.available_drinks()) based on this customer's likes and
        dislikes.

        Low-patience customers (patience <= 2) are strict: they refuse any
        drink that has a disliked tag at all. Everyone else will still
        consider those drinks, just scored lower. Either way, among the
        drinks left, whichever matches the most liked tags (and fewest
        disliked tags) wins.

        Returns the chosen Drink, or None if available_drinks is empty.
        """
        if not available_drinks:
            return None

        # Conditional expression: pick the strict or lenient candidate
        # list depending on how patient this customer is.
        strict = self.patience <= 2
        candidates = (
            [drink for drink in available_drinks if not (drink.tags & self.dislikes)]
            if strict
            else available_drinks
        )

        if not candidates:
            # A picky customer whose dislikes rule out everything on offer
            # still has to order *something* rather than walk out empty-handed.
            candidates = available_drinks

        def preference_score(drink):
            liked_matches = len(drink.tags & self.likes)
            disliked_matches = len(drink.tags & self.dislikes)
            return liked_matches - disliked_matches

        return max(candidates, key=preference_score)


def load_customers(path):
    """
    Loads customer definitions from a JSON file (see data/customers.json)
    and returns a list of Customer objects.

    Uses a `with` statement so the file handle is always closed, even if
    something goes wrong while reading it.
    """
    with open(path) as f:
        raw_customers = json.load(f)

    customers = []
    for entry in raw_customers:
        customers.append(
            Customer(
                name=entry["name"],
                likes=entry.get("likes", []),
                dislikes=entry.get("dislikes", []),
                patience=entry.get("patience", 3),
            )
        )
    return customers
