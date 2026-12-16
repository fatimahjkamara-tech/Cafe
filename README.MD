Cozy Sip Cafe

A text-based cafe game written in Python for INST326 (Section 0202). You play as the owner of a small cafe. Customers order drinks, you make each drink by typing its ingredients, and after closing each day you decide how to spend the money the cafe earned.

Group members: Fatimah Kamara, Miguel Lopez, Fernando Barrios, Olaoluwa Falaye

Files in this repository
main.py	TODO: describe (starting point for the player)
menu.py	Defines Drink and Menu. A Drink stores its name, price, recipe and tags and checks whether the player made it correctly. A Menu holds every drink, lists the ones the cafe can currently offer, and recommends substitutes when an order cannot be made.
inventory.py
customer.py	
finance.py	
cafe.py	
test_menu.py	Automated tests for menu.py, run with pytest.
contributions.csv	Record of which teammate wrote which function and which required techniques each one claims.
README.md	This file.


How to run the program



How it works:

It asks Menu.available_drinks for every drink whose ingredients are all unlocked.
It skips the drink that was ordered and any drink that is also out of stock (checked with Inventory.missing_ingredients).
It scores each remaining drink:
+2 for each tag it shares with the ordered drink
+1 for each of its tags the customer likes
-2 for each of its tags the customer dislikes
It drops any drink scoring 0 or less.
It sorts the rest with sorted() and a key function: highest score first, then the price closest to the original order, then alphabetical order.
It returns the top results as (drink, score) pairs.

Supporting functions: Menu.available_drinks (menu.py) and Inventory.missing_ingredients (inventory.py). The method does not change any game state.

Contribution record

See contributions.csv.

Annotated bibliography

Testing evidence
