from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QFormLayout,
    QComboBox, QLineEdit, QPushButton, QLabel, QDateEdit,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from PyQt6.QtCore import QDate
from PyQt6.QtGui import QIcon
import sys
from App.features.repository import create, get_all


class CarbonTrackerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Carbon Footprint Tracker")
        self.setWindowIcon(QIcon("App/image/logo.png"))
        self.setGeometry(100, 100, 600, 500)

        self.layout = QVBoxLayout()
        self.form_layout = QFormLayout()

        # Category dropdown
        self.category_dropdown = QComboBox()
        self.category_dropdown.addItems(["Transportation", "Energy", "Food", "Waste"])

        # Activity dropdown
        self.activity_dropdown = QComboBox()
        self.update_activity_dropdown("Transportation")
        self.category_dropdown.currentTextChanged.connect(self.update_activity_dropdown)

        # Amount input
        self.amount_input = QLineEdit()

        # Unit dropdown
        self.unit_input = QComboBox()
        self.unit_input.addItem("Kilowatt-hour (kWh)", "kWh")
        self.unit_input.addItem("Kilometer (km)", "km")
        self.unit_input.addItem("Kilogram (kg)", "kg")
        self.unit_input.addItem("Hour (hr)", "hr")

        # Carbon value inout
        self.carbon_input = QLineEdit()
        self.carbon_input.setPlaceholderText("Carbon value will automatically calculate if left empty")

        # Date input
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())

        # Buttons
        self.submit_button = QPushButton("Add Record")
        self.submit_button.clicked.connect(self.add_record)

        # Update and delete buttons
        self.update_button = QPushButton("Update Record")
        self.update_button.clicked.connect(self.update_record)

        self.delete_button = QPushButton("Delete Record")
        self.delete_button.clicked.connect(self.delete_record)

        # Status label
        self.status_label = QLabel("")

        # Form layout
        self.form_layout.addRow("Category:", self.category_dropdown)
        self.form_layout.addRow("Activity:", self.activity_dropdown)
        self.form_layout.addRow("Amount:", self.amount_input)
        self.form_layout.addRow("Unit:", self.unit_input)
        self.form_layout.addRow("Carbon Value (kg CO₂e):", self.carbon_input)
        self.form_layout.addRow("Date:", self.date_input)

        self.layout.addLayout(self.form_layout)

        # Buttons
        self.layout.addWidget(self.submit_button)
        self.layout.addWidget(self.update_button)
        self.layout.addWidget(self.delete_button)
        self.layout.addWidget(self.status_label)

        # Table for records
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Category", "Activity", "Amount", "Unit", "Carbon Value", "Date"])
        self.layout.addWidget(self.table)

        # Load records from DB
        self.load_records()

        self.setLayout(self.layout)

    def update_activity_dropdown(self, category):
        self.activity_dropdown.clear()
        activities = {
            "Transportation": ["Car", "Jeep", "Motorcycle", "Bus", "Bicycle"],
            "Energy": ["Electricity", "Gas", "Solar", "Generator"],
            "Food": ["Beef", "Chicken", "Rice", "Vegetables"],
            "Waste": ["Plastic", "Paper", "Metal", "Organic"]
        }
        self.activity_dropdown.addItems(activities.get(category, []))

    def add_record(self):
        category = self.category_dropdown.currentText()
        activity = self.activity_dropdown.currentText()
        amount_text = self.amount_input.text()
        unit = self.unit_input.currentData()
        date_qt = self.date_input.date()

        if not amount_text:
            QMessageBox.warning(self, "Error", "Please enter an amount.")
            return

        try:
            amount = float(amount_text)
        except ValueError:
            QMessageBox.warning(self, "Error", "Amount must be a number.")
            return

        carbon_text = self.carbon_input.text()
        carbon_value = float(carbon_text) if carbon_text.strip() else amount * 0.5  # auto calculate if no input
        date = date_qt.toString("yyyy-MM-dd")

        try:
            create(category, activity, amount, unit, carbon_value, date)
            QMessageBox.information(self, "Success", "Record added successfully!")
            self.amount_input.clear()
            self.carbon_input.clear()
            self.date_input.setDate(QDate.currentDate())
            self.load_records()  # refresh table after adding
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error: {e}")

    def update_record(self):
        selected_row = self.table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, "Error", "Please select a record to update.")
            return

        record_id = int(self.table.item(selected_row, 0).text())

        category = self.category_dropdown.currentText()
        activity = self.activity_dropdown.currentText()
        amount_text = self.amount_input.text()
        unit = self.unit_input.currentData()
        date_qt = self.date_input.date()

        if not amount_text:
            QMessageBox.warning(self, "Error", "Please enter an amount.")
            return

        try:
            amount = float(amount_text)
        except ValueError:
            QMessageBox.warning(self, "Error", "Amount must be a number.")
            return

        carbon_text = self.carbon_input.text()
        carbon_value = float(carbon_text) if carbon_text.strip() else amount * 0.5
        date = date_qt.toString("yyyy-MM-dd")

        try:
            from App.features.repository import conn
            stmt = """
                UPDATE carbon_records
                SET category=?, activity=?, amount=?, unit=?, carbon_value=?, date=?
                WHERE id=?
            """
            conn.execute(stmt, (category, activity, amount, unit, carbon_value, date, record_id))
            conn.commit()
            QMessageBox.information(self, "Success", "Record updated successfully!")
            self.load_records()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error: {e}")

    def delete_record(self):
        selected_row = self.table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, "Error", "Please select a record to delete.")
            return

        record_id = int(self.table.item(selected_row, 0).text())

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete record ID {record_id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            try:
                from App.features.repository import conn
                stmt = "DELETE FROM carbon_records WHERE id=?"
                conn.execute(stmt, (record_id,))
                conn.commit()
                QMessageBox.information(self, "Success", "Record deleted successfully!")
                self.load_records()
            except Exception as e:
                QMessageBox.critical(self, "Database Error", f"Error: {e}")

    def load_records(self):
        try:
            records = get_all()
            self.table.setRowCount(len(records))
            for row_index, row_data in enumerate(records):
                for col_index, value in enumerate(row_data):
                    self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))
        except Exception as e:
            self.status_label.setText(f"Error loading records: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CarbonTrackerApp()
    window.show()
    sys.exit(app.exec())
