class Inventory:
  """Keeps track of the cafe's stock, unlocked ingredients, and catalog."""

  def __init__(self, catalog=None, stock=None, unlocked=None):
    """Initalizes the inventory class"""
    if catalog is not None:
      self.catalog = catalog
    else:
      self.catalog = {}
    if stock is not None:
      self.stock = stock
    else:
      self.stock = {}
    if unlocked is not None:
      self.unlocked = unlocked
    else:
      self.unlocked = set()

  def missing_ingredients(self, drink):
    """Returns a dict of ingredients that are limited and how many units are needed"""
    missing = {}
    for item, needed in drink.recipe.items():
      if item in self.stock:
       in_stock = self.stock[item]
      else:
       in_stock = 0
      if in_stock < needed:
       missing[item] = needed - in_stock
    return missing

  def use_ingredients(self, drink):
    """Removes ingredients used to make a drink from stock or raises a ValueError without changing the stock"""
    missing = self.missing_ingredients(drink)
    if len(missing) > 0:
      short_units = []
      for item, needed in drink.recipe.items():
        if item in missing:
          in_stock = self.stock.get(item, 0)
          short_units.append(
             f"{item}: needs {needed - in_stock} more (in_stock {in_stock}/{needed})"
        )
      raise ValueError(
      f"Not enough ingredients for {drink.name}"
      f"({len(missing)} missing, {sum(missing.values())} total units short): "
        + ", ".join(short_units)
      )
    for item, needed in drink.recipe.items():
      self.stock[item] = self.stock.get(item, 0) - needed
    return self.stock
  
  def restock(self, item, amount):
    """Adds units of a new unlocked ingredient to stock and returns the total cost"""
    if amount<= 0:
      raise ValueError(f"Amount must be valid, got {amount}")
    if item not in self.unlocked:
      raise ValueError(f"{item} is not unlocked")
    if item not in self.catalog:
      raise KeyError(f"{item} is not in catalog")
    unit_cost = self.catalog[item].get("restock_cost", 0)
    self.stock[item] = self.stock.get(item, 0) + amount
    return unit_cost * amount

  def low_stock(self, running_low = 3):
    """Returns a list of ingredients that are running low"""
    low = []
    for item, count in self.stock.items():
      if count<= running_low:
        low.append(item)
    return low
  
  def unlock(self, item):
    """Returns a list of ingredients in the catalog anf returns its price to unlock"""
    if item not in self.catalog:
      raise KeyError(f"{item} not in catalog")
  
    self.unlocked.add(item)
    if item not in self.stock:
        self.stock[item] = 0
    return self.catalog[item].get("unlock_price", 0)

