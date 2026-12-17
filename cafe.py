"""Cafe module for Cozy Sip Cafe.

Cafe ties everything else together: inventory, menu, finances (ledger),
equipment/furniture, and upgrades. Only __init__ is implemented so far --
see PROGRESS.md for what's left (serve_order, comfort_score,
upgrade_equipment, buy_furniture, is_complete).
"""


class Cafe:
    """Daily operations, upgrades, comfort, and win/completion"""
    def __init__(self, inventory, menu, ledger, upgrades, day=1, equipment=None, furniture=None):
        """Initalizes the cafe settings, equipment/furniture"""
        self.inventory = inventory
        self.menu = menu
        self.ledger = ledger
        self.upgrades = upgrades
        self.day = day
        # Use whatever the caller passed in, instead of silently throwing
        # it away and always starting empty.
        self.equipment = equipment if equipment is not None else {}
        self.furniture = furniture if furniture is not None else set()

    def serve_order(self, drink_name):
      """Serves the drink menue by subtracting ingredients and keeping track of revenue."""
      drink = self.menu.get_drink(drink_name)
      self.inventory.use_ingredients(drink)
      self.ledger.record_sale(drink.name, drink.price)
      return f"Served {drink.name}"

    def comfort_score(self):
      """Calculates the total comofrt points from current furniture."""
      score = 0
      for item in self.furniture:
          info = self.upgrades.get(item, {})
          score += info.get("comfort", 1)
      return score

    def upgrade_equipment(self, equip_name):
      """Upgrades equipment by one level and records the cost"""
      if equip_name not in self.upgrades:
          raise KeyError(f"{equip_name} not in upgrades")

      current_level = self.equipment.get(equip_name, 0)
      cost = self.upgrades[equip_name].get("cost", 0)
      self.ledger.record_expenses(f"Upgrade {equip_name}", cost)
      self.equipment[equip_name] = current_level + 1
      return self.equipment[equip_name]


