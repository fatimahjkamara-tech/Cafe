class Cafe:
  def __init__(self, inventory, menu, ledger, upgrades, day=1, equipment = None, furniture = None):
  self.inventory = inventory
  self.menu = menu
  self.ledger = ledger
  self.upgrades = upgrades
  self.day = day
  self.equipment = {}
  self.furniture = set()
