import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Форма + таблица")
        self.resize(450, 350)
        self.filled_rows = 0

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.name_input = QLineEdit()
        self.city_input = QLineEdit()
        self.add_button = QPushButton("Добавить")

        form_layout = QFormLayout()
        form_layout.addRow("Имя:", self.name_input)
        form_layout.addRow("Город:", self.city_input)
        form_layout.addRow(self.add_button)

        self.table = QTableWidget()
        self.table.setRowCount(5)
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Имя", "Город"])

        main_layout = QVBoxLayout(central_widget)
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.table)

        self.setStyleSheet("""
            QLineEdit {
                padding: 5px;
                border: 1px solid #b0b8c4;
                border-radius: 4px;
            }
            QLineEdit:focus {
                border: 1px solid #0078d4;
            }
            QPushButton {
                background-color: #0078d4;
                color: white;
                padding: 6px 12px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)

        self.add_button.clicked.connect(self.add_record)

    @Slot()
    def add_record(self):
        if self.filled_rows >= 5:
            return

        name = self.name_input.text().strip()
        city = self.city_input.text().strip()
        if not name or not city:
            return

        self.table.setItem(self.filled_rows, 0, QTableWidgetItem(name))
        self.table.setItem(self.filled_rows, 1, QTableWidgetItem(city))
        self.filled_rows += 1

        self.name_input.clear()
        self.city_input.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())