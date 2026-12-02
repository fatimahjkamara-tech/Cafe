class Finance:
    def __init__(self):
        self.transactions = []

    def calculate_daily_profit(self, day):
        daily_amounts = [
            amount
            for transaction_day, description, amount in self.transactions
            if transaction_day == day
        ]

        return sum(daily_amounts)
