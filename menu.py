"""Menu module for Cozy Sip Cafe.

Holds the Drink class. A Drink knows its recipe and can check whether
the player made it correctly.
"""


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


if __name__ == "__main__":
    latte = Drink(
        "Latte",
        4.50,
        {"espresso": 1, "milk": 2},
        {"hot", "coffee", "milk"},
    )
    print(latte)

    print("Perfect attempt:", latte.compare_attempt(["espresso", "milk"]))
    print("Wrong attempt:  ", latte.compare_attempt(["espresso", "sugar"]))