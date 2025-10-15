from datetime import datetime

class CarbonFootprintRecord:
    def __init__(self, id, category, activity, amount, unit, carbon_value=0.0, date=None):
        self.id = id
        self.category = category
        self.activity = activity
        self.amount = amount
        self.unit = unit
        self.carbon_value = carbon_value
        if date:
            self.date = date
        else:
            self.date = datetime.now().strftime("%Y-%m-%d")

    def dict_storing(self):
        return {
            "id": self.id,
            "category": self.category,
            "activity": self.activity,
            "amount": self.amount,
            "unit": self.unit,
            "carbon_value": self.carbon_value,
            "date": self.date
        }
