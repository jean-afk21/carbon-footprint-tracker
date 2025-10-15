import sqlite3
from datetime import datetime

conn = sqlite3.connect("carbon_tracker.db")

def init_table():
    stmt = """
        CREATE TABLE IF NOT EXISTS carbon_records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            activity TEXT NOT NULL,
            amount REAL NOT NULL,
            unit TEXT NOT NULL,
            carbon_value REAL DEFAULT 0.0,
            date TEXT
        )
    """
    conn.execute(stmt)
    conn.commit()

def input_data() -> dict:
    category = input("Enter Category (Transportation, Electricity, Food, Waste, etc.): ")
    activity = input("Enter Activity (Ex. Jeep ride, Charging phone): ")
    amount = float(input("Enter Amount: "))
    unit = input("Enter Unit (km, kWh, kg, hrs, etc.): ")

    carbon_value = input("Enter Carbon Value (press Enter to skip): ")
    carbon_value = float(carbon_value) if carbon_value else 0.0

    date = datetime.now().strftime("%Y-%m-%d")

    data = {
        "category": category,
        "activity": activity,
        "amount": amount,
        "unit": unit,
        "carbon_value": carbon_value,
        "date": date
    }

    return data

def create(category, activity, amount, unit, carbon_value, date):
    stmt = """
        INSERT INTO carbon_records (category, activity, amount, unit, carbon_value, date)
        VALUES (?, ?, ?, ?, ?, ?)
    """
    conn.execute(stmt, (category, activity, amount, unit, carbon_value, date))
    conn.commit()
    print("Record added successfully!")

def get_all():
    stmt = """
        SELECT id, category, activity, amount, unit, carbon_value, date
        FROM carbon_records
        ORDER BY date DESC
    """
    rows = conn.execute(stmt).fetchall()
    return rows


def read():
    stmt = "SELECT * FROM carbon_records"
    rows = conn.execute(stmt).fetchall()

    print(f"{'ID':>3} | {'CATEGORY':15} | {'ACTIVITY':20} | {'AMOUNT':7} | {'UNIT':6} | {'C.VALUE':8} | {'DATE'}")
    print("-" * 80)
    for row in rows:
        id, category, activity, amount, unit, carbon_value, date = row
        print(f"{id:>3} | {category:15} | {activity:20} | {amount:<7} | {unit:6} | {carbon_value:<8} | {date}")

    return rows

def find(id: int) -> tuple | None:
    stmt = "SELECT * FROM carbon_records WHERE id=?"
    row = conn.execute(stmt, (id,)).fetchone()
    return row

def update():
    id = int(input("Enter ID to update: "))
    old_data = find(id)

    if not old_data:
        print("Record not found!")
        return

    print("Leave blank to keep old value.")
    new_data = input_data()

    _, category, activity, amount, unit, carbon_value, date = old_data

    if new_data["category"]:
        category = new_data["category"]
    if new_data["activity"]:
        activity = new_data["activity"]
    if new_data["amount"]:
        amount = new_data["amount"]
    if new_data["unit"]:
        unit = new_data["unit"]
    if new_data["carbon_value"]:
        carbon_value = new_data["carbon_value"]

    stmt = """
        UPDATE carbon_records
        SET category=?, activity=?, amount=?, unit=?, carbon_value=?, date=?
        WHERE id=?
    """
    conn.execute(stmt, (category, activity, amount, unit, carbon_value, date, id))
    conn.commit()
    print("Record updated successfully!")

def delete():
    id = int(input("Enter ID to delete: "))
    stmt = "DELETE FROM carbon_records WHERE id=?"
    conn.execute(stmt, (id,))
    conn.commit()
    print("The record have been deleted successfully!")

init_table()
