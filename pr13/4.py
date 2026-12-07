import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                               QLineEdit, QPushButton, QTableView)
from PySide6.QtSql import QSqlDatabase, QSqlQuery, QSqlTableModel
from PySide6.QtCore import Qt

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Справочник")
        self.resize(600, 450)

        root = QVBoxLayout(self)

        form = QHBoxLayout()
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Имя")
        self.city_edit = QLineEdit()
        self.city_edit.setPlaceholderText("Город")
        self.add_btn = QPushButton("Добавить")
        self.add_btn.clicked.connect(self.add_person)
        form.addWidget(self.name_edit)
        form.addWidget(self.city_edit)
        form.addWidget(self.add_btn)

        self.view = QTableView()
        root.addLayout(form)
        root.addWidget(self.view)

        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName("people.db")
        if not self.db.open():
            self.add_btn.setEnabled(False)
            return

        q = QSqlQuery(self.db)
        q.exec("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL
            )
        """)

        self.model = QSqlTableModel(db=self.db)
        self.model.setTable("people")
        self.model.setEditStrategy(QSqlTableModel.OnManualSubmit)
        self.model.select()
        self.model.setHeaderData(0, Qt.Orientation.Horizontal, "ID")
        self.model.setHeaderData(1, Qt.Orientation.Horizontal, "Имя")
        self.model.setHeaderData(2, Qt.Orientation.Horizontal, "Город")

        self.view.setModel(self.model)

    def add_person(self):
        name = self.name_edit.text().strip()
        city = self.city_edit.text().strip()
        if not name or not city:
            return

        q = QSqlQuery(self.db)
        q.prepare("INSERT INTO people (name, city) VALUES (:name, :city)")
        q.bindValue(":name", name)
        q.bindValue(":city", city)
        if not q.exec():
            print("Ошибка:", q.lastError().text())
            return

        self.model.select()

        self.name_edit.clear()
        self.city_edit.clear()

    def closeEvent(self, event):
        if self.db.isOpen():
            self.db.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
