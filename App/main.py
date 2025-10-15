import sys
from PyQt6.QtWidgets import QApplication
from App.shell.main_window import MainWindow
from App.features.view import CarbonTrackerApp


def build_carbon_tracker():
    return CarbonTrackerApp()


def main():
    app = QApplication(sys.argv)
    try:
        with open("App/core/styles.qss", "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        pass

    # Create main window
    window = MainWindow()
    window.add_feature("Carbon Tracker", build_carbon_tracker)
    window.resize(900, 560)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
