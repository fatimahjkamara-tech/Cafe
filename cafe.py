"""Cafe module for Cozy Sip Cafe.

Cafe ties everything else together: inventory, menu, finances (ledger),
equipment/furniture, and upgrades. Only __init__ is implemented so far --
see PROGRESS.md for what's left (serve_order, comfort_score,
upgrade_equipment, buy_furniture, is_complete).
"""


class Cafe:
    def __init__(self, inventory, menu, ledger, upgrades, day=1, equipment=None, furniture=None):
        self.inventory = inventory
        self.menu = menu
        self.ledger = ledger
        self.upgrades = upgrades
        self.day = day
        # Use whatever the caller passed in, instead of silently throwing
        # it away and always starting empty.
        self.equipment = equipment if equipment is not None else {}
        self.furniture = furniture if furniture is not None else set()
