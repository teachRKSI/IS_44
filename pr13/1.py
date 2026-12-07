import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
from PySide6.QtSql import QSqlDatabase

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SQLite Connect")
        self.resize(400, 200)

        self.db = None

        layout = QVBoxLayout(self)
        self.label = QLabel("Не подключено")
        self.label.setWordWrap(True)
        self.button = QPushButton("Подключиться")
        self.button.clicked.connect(self.connect_db)

        layout.addWidget(self.label)
        layout.addWidget(self.button)

    def connect_db(self):
        if self.db is not None and self.db.isOpen():
            self.label.setText("Подключено к SQLite")
            return

        if "QSQLITE" not in QSqlDatabase.drivers():
            self.label.setText("Драйвер QSQLITE недоступен")
            return

        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName("test.db")

        if not self.db.open():
            self.label.setText(f"Ошибка: {self.db.lastError().text()}")
            QSqlDatabase.removeDatabase(self.db.connectionName())
            self.db = None
        else:
            self.label.setText("Подключено к SQLite")

    def closeEvent(self, event):
        if self.db is not None and self.db.isOpen():
            self.db.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
