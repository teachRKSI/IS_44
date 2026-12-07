import sys
from PySide6.QtCore import Slot
from PySide6.QtSql import QSqlDatabase
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class DriverSwitcherWindow(QWidget):
    CONN_NAME = "active_driver_conn"

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Смена драйвера")
        self.resize(360, 160)
        self.db = None

        self.db_combo = QComboBox()
        self.db_combo.addItems(["SQLite", "PostgreSQL"])

        self.connect_button = QPushButton("Подключиться")
        self.status_label = QLabel("Выберите СУБД и нажмите «Подключиться»")
        self.status_label.setWordWrap(True)

        self.connect_button.clicked.connect(self.switch_database)

        layout = QVBoxLayout(self)
        layout.addWidget(self.db_combo)
        layout.addWidget(self.connect_button)
        layout.addWidget(self.status_label)

    def _close_current_connection(self):
        if self.db is not None:
            if self.db.isOpen():
                self.db.close()
            self.db = None
        if QSqlDatabase.contains(self.CONN_NAME):
            QSqlDatabase.removeDatabase(self.CONN_NAME)

    @Slot()
    def switch_database(self):
        self._close_current_connection()

        choice = self.db_combo.currentText()
        if choice == "SQLite":
            self.db = QSqlDatabase.addDatabase("QSQLITE", self.CONN_NAME)
            self.db.setDatabaseName("local.db")
        else:
            self.db = QSqlDatabase.addDatabase("QPSQL", self.CONN_NAME)
            self.db.setHostName("localhost")
            self.db.setDatabaseName("testdb")
            self.db.setUserName("postgres")
            self.db.setPassword("postgres")

        if not self.db.isValid():
            self.status_label.setText(f"Ошибка: драйвер недоступен ({self.db.lastError().text()})")
            self._close_current_connection()
            return

        if self.db.open():
            self.status_label.setText(f"Подключено: {self.db.driverName()}")
        else:
            self.status_label.setText(f"Ошибка: {self.db.lastError().text()}")
            self._close_current_connection()

    def closeEvent(self, event):
        self._close_current_connection()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DriverSwitcherWindow()
    window.show()
    sys.exit(app.exec())