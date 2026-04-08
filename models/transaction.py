

class Transaction:
    def __init__(self, id, amount, type, category, date, created_at, description):
        self.id = id
        self.amount = amount
        self.type = type
        self.category = category
        self.date = date
        self.created_at = created_at
        self.description = description

    def __str__(self):
        return f"{self.amount} - {self.type} - {self.category}"
