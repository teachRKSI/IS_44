import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QPushButton,
                               QTableView)
from PySide6.QtSql import QSqlDatabase, QSqlQuery, QSqlTableModel
from PySide6.QtCore import Qt

def seed_products(db: QSqlDatabase):
    q = QSqlQuery(db)
    q.exec("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    q.exec("SELECT COUNT(*) FROM products")
    if q.next() and q.value(0) == 0:
        q.prepare("INSERT INTO products (name, price) VALUES (:name, :price)")
        for name, price in [("Хлеб", 40.0), ("Молоко", 90.0),
                            ("Сыр", 350.0), ("Яблоки", 120.0)]:
            q.bindValue(":name", name)
            q.bindValue(":price", price)
            q.exec()


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Products")
        self.resize(500, 400)

        layout = QVBoxLayout(self)
        self.view = QTableView()
        self.refresh_btn = QPushButton("Обновить")
        self.refresh_btn.clicked.connect(self.refresh)
        layout.addWidget(self.view)
        layout.addWidget(self.refresh_btn)

        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName("products.db")
        if not self.db.open():
            self.refresh_btn.setEnabled(False)
            return

        seed_products(self.db)

        self.model = QSqlTableModel(db=self.db)
        self.model.setTable("products")
        self.model.setEditStrategy(QSqlTableModel.OnManualSubmit)
        self.model.select()

        self.model.setHeaderData(0, Qt.Orientation.Horizontal, "ID")
        self.model.setHeaderData(1, Qt.Orientation.Horizontal, "Название")
        self.model.setHeaderData(2, Qt.Orientation.Horizontal, "Цена")

        self.view.setModel(self.model)

    def refresh(self):
        self.model.select()

    def closeEvent(self, event):
        if self.db.isOpen():
            self.db.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
