class Inventory:
  def __init__(self, catalog, stock, unlocked):
    self.catalog = catalog
    self.stock = stock
    self.unlocked = set(unlocked)


