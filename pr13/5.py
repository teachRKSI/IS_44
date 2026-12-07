import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QComboBox,
                               QPushButton, QLabel)
from PySide6.QtSql import QSqlDatabase


PROFILES = {
    "SQLite": {
        "driver": "QSQLITE",
        "params": {"database": "local.db"},
    },
    "PostgreSQL": {
        "driver": "QPSQL",
        "params": {"host": "localhost", "database": "testdb",
                   "user": "postgres", "password": "postgres", "port": 5432},
    },
}


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Смена драйвера")
        self.resize(450, 200)

        self.db = None

        layout = QVBoxLayout(self)
        self.combo = QComboBox()
        self.combo.addItems(PROFILES.keys())
        self.connect_btn = QPushButton("Подключиться")
        self.connect_btn.clicked.connect(self.connect_db)
        self.label = QLabel("Не подключено")
        self.label.setWordWrap(True)

        layout.addWidget(self.combo)
        layout.addWidget(self.connect_btn)
        layout.addWidget(self.label)

    def close_current(self):
        if self.db is not None:
            name = self.db.connectionName()
            if self.db.isOpen():
                self.db.close()
            self.db = None
            QSqlDatabase.removeDatabase(name)

    def connect_db(self):
        self.close_current()

        profile = PROFILES[self.combo.currentText()]
        driver = profile["driver"]

        if driver not in QSqlDatabase.drivers():
            self.label.setText(f"Драйвер {driver} недоступен")
            return

        db = QSqlDatabase.addDatabase(driver)
        params = profile["params"]

        if "database" in params:
            db.setDatabaseName(params["database"])
        if "host" in params:
            db.setHostName(params["host"])
        if "user" in params:
            db.setUserName(params["user"])
        if "password" in params:
            db.setPassword(params["password"])
        if "port" in params:
            db.setPort(params["port"])

        if not db.open():
            self.label.setText(f"Ошибка: {db.lastError().text()}")
            QSqlDatabase.removeDatabase(db.connectionName())
            return

        self.db = db
        self.label.setText(f"Подключено: {self.db.driverName()}")

    def closeEvent(self, event):
        self.close_current()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
