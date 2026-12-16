"""Menu module for Cozy Sip Cafe.

Holds the Drink and Menu classes. A Drink knows its recipe and can check
whether the player made it correctly. A Menu holds every drink the cafe
could sell and can recommend substitutes when an order cannot be made.
"""

import json


class Drink:
    """One drink the cafe can sell.

    Attributes:
        name (str): the drink's name.
        price (float): the selling price.
        recipe (dict): ingredient names mapped to the units required.
        tags (set): descriptive words such as "hot", "coffee", "milk".
    """

    def __init__(self, name, price, recipe, tags=None):
        self.name = name
        self.price = price
        self.recipe = recipe
        self.tags = set(tags) if tags else set()

    def compare_attempt(self, attempt):
        """Compare the ingredients the player typed with the recipe.

        Args:
            attempt (list or set of str): ingredient names the player typed.

        Returns:
            tuple of two sets: (missing, extra).
                missing: ingredients in the recipe the player left out.
                extra: ingredients the player added that do not belong.
            Two empty sets mean a perfect drink.

        Side effects:
            None. Does not change the game state.
        """
        needed = set(self.recipe)
        made = {item.strip().lower() for item in attempt if item.strip()}

        missing = needed - made
        extra = made - needed
        return missing, extra

    def __str__(self):
        tag_text = ", ".join(sorted(self.tags))
        return f"{self.name} - ${self.price:.2f} ({tag_text})"


class Menu:
    """The cafe's full drink list.

    Attributes:
        drinks (dict): drink names mapped to Drink instances.
    """

    def __init__(self, drinks=None):
        """Create a menu.

        Args:
            drinks (list of Drink, optional): drinks to start with.
        """
        self.drinks = {}
        if drinks:
            for drink in drinks:
                self.add_drink(drink)

    @classmethod
    def from_file(cls, path):
        """Build a menu from a JSON file.

        The file is a list of objects, one per drink, for example:
            [{"name": "Latte", "price": 4.5,
              "recipe": {"espresso": 1, "milk": 2},
              "tags": ["hot", "coffee", "milk"]}]

        Args:
            path (str): path to the JSON file.

        Returns:
            Menu: a menu containing every drink in the file.
        """
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls([
            Drink(d["name"], d["price"], d["recipe"], d.get("tags"))
            for d in data
        ])

    def add_drink(self, drink):
        """Add a drink to the menu, replacing any drink with the same name.

        Args:
            drink (Drink): the drink to add.

        Side effects:
            Changes self.drinks.
        """
        self.drinks[drink.name] = drink

    def available_drinks(self, unlocked):
        """Return the drinks whose ingredients are all unlocked.

        New drinks appear here automatically once the player unlocks the
        last ingredient they need.

        Args:
            unlocked (set of str): ingredient names the cafe may use.

        Returns:
            list of Drink: the drinks that can be offered, in name order.
        """
        unlocked = set(unlocked)
        return [
            drink
            for name, drink in sorted(self.drinks.items())
            if set(drink.recipe) <= unlocked
        ]

    def rank_substitutes(self, ordered, customer, inventory, max_suggestions=3):
        """Recommend the best alternatives when an order cannot be made.

        This is our required algorithm. Every other drink the cafe can make
        right now gets a score:
            +2 for each tag it shares with the drink the customer ordered
            +1 for each of its tags the customer likes
            -2 for each of its tags the customer dislikes
        Drinks that score 0 or less are not suitable and are left out. The
        rest are sorted best first. Ties go to the drink whose price is
        closest to the original order, then to alphabetical order.

        Args:
            ordered (Drink): the drink the customer asked for.
            customer (Customer): the customer; uses their likes and dislikes.
            inventory (Inventory): the stockroom; uses its unlocked
                ingredients and its missing_ingredients method.
            max_suggestions (int): the most drinks to return. Default 3.

        Returns:
            list of (Drink, int) tuples, best first. Empty if nothing
            suitable can be made.

        Side effects:
            None. Does not change the game state.
        """
        likes = set(getattr(customer, "likes", ()))
        dislikes = set(getattr(customer, "dislikes", ()))

        scored = []
        for drink in self.available_drinks(inventory.unlocked):
            if drink.name == ordered.name:
                continue
            # Skip drinks we are also out of stock for.
            if inventory.missing_ingredients(drink):
                continue

            score = (
                2 * len(drink.tags & ordered.tags)
                + len(drink.tags & likes)
                - 2 * len(drink.tags & dislikes)
            )
            if score > 0:
                scored.append((drink, score))

        ranked = sorted(
            scored,
            key=lambda pair: (
                -pair[1],
                abs(pair[0].price - ordered.price),
                pair[0].name,
            ),
        )
        return ranked[:max_suggestions]


if __name__ == "__main__":
    # Small demonstration: run "python menu.py"
    latte = Drink("Latte", 4.50, {"espresso": 1, "milk": 2},
                  {"hot", "coffee", "milk"})
    print(latte)
    print("Perfect attempt:", latte.compare_attempt(["espresso", "milk"]))
    print("Wrong attempt:  ", latte.compare_attempt(["espresso", "sugar"]))

    # Stand-ins so the substitution demo runs without the other modules.
    class DemoInventory:
        def __init__(self, stock):
            self.stock = stock
            self.unlocked = set(stock)

        def missing_ingredients(self, drink):
            return {
                item: units - self.stock.get(item, 0)
                for item, units in drink.recipe.items()
                if self.stock.get(item, 0) < units
            }

    class DemoCustomer:
        likes = {"sweet"}
        dislikes = {"iced"}

    menu = Menu([
        latte,
        Drink("Americano", 3.50, {"espresso": 1, "water": 2},
              {"hot", "coffee"}),
        Drink("Mocha", 5.00, {"espresso": 1, "milk": 2, "chocolate": 1},
              {"hot", "coffee", "milk", "sweet"}),
        Drink("Iced Tea", 3.00, {"tea": 1, "ice": 2}, {"iced", "tea"}),
        Drink("Chai", 4.25, {"tea": 1, "oat milk": 2, "spice": 1},
              {"hot", "tea", "milk", "sweet"}),
    ])
    # The cafe is out of milk, so the latte cannot be made.
    stock = {"espresso": 5, "milk": 0, "water": 9, "chocolate": 3,
             "tea": 4, "ice": 6, "oat milk": 4, "spice": 2}

    print("\nOut of milk. Substitutes for a Latte:")
    for drink, score in menu.rank_substitutes(latte, DemoCustomer(),
                                              DemoInventory(stock)):
        print(f"  {score}: {drink}")