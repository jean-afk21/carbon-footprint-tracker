from .models import CarbonFootprintRecord
from .repository import create, read, update, delete, find

class CarbonService:
    def __init__(self):
        pass

    def validate(self, record: CarbonFootprintRecord):
        if not record.category.strip():
            raise ValueError("Category is required.")
        if not record.activity.strip():
            raise ValueError("Activity is required.")
        if record.amount <= 0:
            raise ValueError("Amount must be greater than 0.")
        if not record.unit.strip():
            raise ValueError("Unit is required.")

    def add_record(self, record: CarbonFootprintRecord):
        self.validate(record)
        create()
        print("Record successfully added.")

    def list_records(self):
        return read()

    def update_record(self):
        update()

    def delete_record(self):
        delete()
