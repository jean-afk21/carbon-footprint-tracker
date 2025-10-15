from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QListWidget,
    QStackedWidget,
    QListWidgetItem,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Carbon Footprint Tracker")
        self.setMinimumSize(900, 560)

        container = QWidget()
        layout = QHBoxLayout(container)
        self.setCentralWidget(container)

        # Sidebar on the left
        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(200)
        layout.addWidget(self.sidebar)

        # Main area where features appear
        self.stack = QStackedWidget()
        layout.addWidget(self.stack)

        self.features = {}

        self.sidebar.currentRowChanged.connect(self.stack.setCurrentIndex)

    def add_feature(self, name: str, factory):

        widget = factory()
        self.features[name] = widget

        item = QListWidgetItem(name)
        self.sidebar.addItem(item)
        self.stack.addWidget(widget)
