class Customer:
    def __init__(self, name):
        self.name = name

    def calculate_satisfaction(self, correct_order, upgrade_bonus=0):
        if correct_order:
            satisfaction = 80
        else:
            satisfaction = 30

        satisfaction += upgrade_bonus

        return min(satisfaction, 100)
