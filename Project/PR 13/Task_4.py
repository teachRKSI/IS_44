import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtSql import QSqlDatabase, QSqlQuery, QSqlTableModel
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QTableView,
    QVBoxLayout,
    QWidget,
)


class DirectoryWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Справочник")
        self.resize(480, 360)

        self.db = QSqlDatabase.addDatabase("QSQLITE", "people_conn")
        self.db.setDatabaseName("people.db")
        self.db.open()

        query = QSqlQuery(self.db)
        query.exec("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL
            )
        """)

        self.name_input = QLineEdit()
        self.city_input = QLineEdit()
        self.add_button = QPushButton("Добавить")

        form_layout = QFormLayout()
        form_layout.addRow("Имя:", self.name_input)
        form_layout.addRow("Город:", self.city_input)
        form_layout.addRow(self.add_button)

        self.model = QSqlTableModel(self, self.db)
        self.model.setTable("people")
        self.model.setHeaderData(0, Qt.Horizontal, "ID")
        self.model.setHeaderData(1, Qt.Horizontal, "Имя")
        self.model.setHeaderData(2, Qt.Horizontal, "Город")
        self.model.select()

        self.view = QTableView()
        self.view.setModel(self.model)

        main_layout = QVBoxLayout(self)
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.view)

        self.add_button.clicked.connect(self.add_person)

    @Slot()
    def add_person(self):
        name = self.name_input.text().strip()
        city = self.city_input.text().strip()
        if not name or not city:
            return

        query = QSqlQuery(self.db)
        query.prepare("INSERT INTO people (name, city) VALUES (:name, :city)")
        query.bindValue(":name", name)
        query.bindValue(":city", city)
        if query.exec():
            self.model.select()
            self.name_input.clear()
            self.city_input.clear()

    def closeEvent(self, event):
        self.model = None
        if self.db.isOpen():
            self.db.close()
        self.db = None
        QSqlDatabase.removeDatabase("people_conn")
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DirectoryWindow()
    window.show()
    sys.exit(app.exec())