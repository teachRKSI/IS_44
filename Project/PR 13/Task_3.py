import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtSql import QSqlDatabase, QSqlQuery, QSqlTableModel
from PySide6.QtWidgets import QApplication, QPushButton, QTableView, QVBoxLayout, QWidget


class ProductsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Товары (QSqlTableModel)")
        self.resize(460, 300)

        self.db = QSqlDatabase.addDatabase("QSQLITE", "products_conn")
        self.db.setDatabaseName("products.db")
        self.db.open()

        self._init_data()

        self.model = QSqlTableModel(self, self.db)
        self.model.setTable("products")
        self.model.setHeaderData(0, Qt.Horizontal, "ID")
        self.model.setHeaderData(1, Qt.Horizontal, "Название")
        self.model.setHeaderData(2, Qt.Horizontal, "Цена")
        self.model.select()

        self.view = QTableView()
        self.view.setModel(self.model)

        self.refresh_button = QPushButton("Обновить")
        self.refresh_button.clicked.connect(self.refresh_table)

        layout = QVBoxLayout(self)
        layout.addWidget(self.view)
        layout.addWidget(self.refresh_button)

    def _init_data(self):
        query = QSqlQuery(self.db)
        query.exec("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)
        query.exec("SELECT COUNT(*) FROM products")
        if query.next() and query.value(0) == 0:
            items = [
                ("Клавиатура", 3500.0),
                ("Мышь", 1800.0),
                ("Монитор", 24900.0),
                ("Наушники", 4200.0),
            ]
            query.prepare("INSERT INTO products (name, price) VALUES (:name, :price)")
            for name, price in items:
                query.bindValue(":name", name)
                query.bindValue(":price", price)
                query.exec()

    @Slot()
    def refresh_table(self):
        self.model.select()

    def closeEvent(self, event):
        self.model = None
        if self.db.isOpen():
            self.db.close()
        self.db = None
        QSqlDatabase.removeDatabase("products_conn")
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProductsWindow()
    window.show()
    sys.exit(app.exec())