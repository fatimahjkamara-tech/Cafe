class Inventory:
  def __init__(self, catalog, stock, unlocked):
    self.catalog = catalog
    self.stock = stock
    self.unlocked = set(unlocked)

  def missing_drink(self, drink):

  def use_ingredient(self, drink)

  def restock(self, ingredients, units)

  def low_stock(self, ingredients)

  def unlock(self, ingredient)


