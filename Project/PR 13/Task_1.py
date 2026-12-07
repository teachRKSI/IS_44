import sys
from PySide6.QtCore import Slot
from PySide6.QtSql import QSqlDatabase
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget


class SqliteConnectWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Подключение к SQLite")
        self.resize(340, 140)
        self.db = None

        self.status_label = QLabel("Статус: не подключено")
        self.connect_button = QPushButton("Подключиться")
        self.connect_button.clicked.connect(self.connect_to_db)

        layout = QVBoxLayout(self)
        layout.addWidget(self.status_label)
        layout.addWidget(self.connect_button)

    @Slot()
    def connect_to_db(self):
        if self.db is not None and self.db.isOpen():
            self.status_label.setText("Подключено к SQLite")
            return

        if "QSQLITE" not in QSqlDatabase.drivers():
            self.status_label.setText("Ошибка: драйвер QSQLITE недоступен")
            return

        if QSqlDatabase.contains("sqlite_conn"):
            self.db = QSqlDatabase.database("sqlite_conn")
        else:
            self.db = QSqlDatabase.addDatabase("QSQLITE", "sqlite_conn")
            self.db.setDatabaseName("test.db")

        if self.db.open():
            self.status_label.setText("Подключено к SQLite")
        else:
            self.status_label.setText(f"Ошибка: {self.db.lastError().text()}")

    def closeEvent(self, event):
        if self.db is not None:
            if self.db.isOpen():
                self.db.close()
            self.db = None
            QSqlDatabase.removeDatabase("sqlite_conn")
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SqliteConnectWindow()
    window.show()
    sys.exit(app.exec())