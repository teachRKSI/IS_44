import sys
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QColor
from PySide6.QtWidgets import (
    QApplication, QDialog, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTableWidget, QTableWidgetItem, QTabWidget, QMessageBox,
    QVBoxLayout, QHBoxLayout, QHeaderView, QAbstractItemView
)
from database import Database
from forms import ProductForm, OrderForm


class LoginWindow(QDialog):
    def __init__(self, database):
        super().__init__()
        self.database = database
        self.setWindowTitle("Вход в книжный магазин")
        self.setFixedWidth(360)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Книжный магазин", objectName="heading"))
        self.login = QLineEdit()
        self.login.setPlaceholderText("Логин")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Пароль")
        self.password.setEchoMode(QLineEdit.Password)
        enter = QPushButton("Войти")
        guest = QPushButton("Войти как гость")
        layout.addWidget(self.login)
        layout.addWidget(self.password)
        layout.addWidget(enter)
        layout.addWidget(guest)
        enter.clicked.connect(self.sign_in)
        guest.clicked.connect(self.guest)

    def sign_in(self):
        login = self.login.text().strip()
        password = self.password.text()
        if not login or not password.strip():
            QMessageBox.warning(self, "Вход", "Заполните логин и пароль")
            return
        users = self.database.rows("""SELECT users.full_name, roles.name FROM users
            JOIN roles ON roles.id = users.role_id
            WHERE login=:login AND password=:password""", login=login, password=password)
        if not users:
            QMessageBox.warning(self, "Вход", "Неверный логин или пароль")
            return
        self.name, self.role = users[0]
        self.accept()

    def guest(self):
        self.name = "Гость"
        self.role = "guest"
        self.accept()


class ShopWindow(QDialog):
    def __init__(self, database, name, role):
        super().__init__()
        self.database = database
        self.role = role
        self.setWindowTitle("Книжный магазин")
        self.resize(990, 680)
        layout = QVBoxLayout(self)
        header = QHBoxLayout()
        header.addWidget(QLabel("Книжный магазин", objectName="heading"))
        header.addStretch()
        header.addWidget(QLabel(name))
        logout = QPushButton("Выйти")
        logout.clicked.connect(self.accept)
        header.addWidget(logout)
        layout.addLayout(header)

        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        catalog = QWidget()
        self.tabs.addTab(catalog, "Товары")
        products = QVBoxLayout(catalog)
        if role in ("manager", "admin"):
            filters = QHBoxLayout()
            self.search = QLineEdit()
            self.search.setPlaceholderText("Поиск по названию")
            self.sort = QComboBox()
            self.sort.addItems(["Без сортировки", "Сначала дешевле", "Сначала дороже"])
            self.discount = QComboBox()
            self.discount.addItems(["Все диапазоны", "0–12,99%", "13–16,99%", "17% и выше"])
            filters.addWidget(self.search, 1)
            filters.addWidget(self.sort)
            filters.addWidget(self.discount)
            products.addLayout(filters)
            self.search.textChanged.connect(self.load_products)
            self.sort.currentIndexChanged.connect(self.load_products)
            self.discount.currentIndexChanged.connect(self.load_products)

        self.products = self.make_table(["Фото", "Название", "Категория", "Цена, ₽", "Остаток", "Скидка"])
        self.products.verticalHeader().setDefaultSectionSize(82)
        self.products.setColumnWidth(0, 76)
        self.products.setColumnWidth(2, 175)
        products.addWidget(self.products)
        if role == "admin":
            self.add_actions(products, self.products, "товар", self.edit_product, self.delete_product)
        self.load_products()

        if role in ("manager", "admin"):
            page = QWidget()
            self.tabs.addTab(page, "Заказы")
            orders = QVBoxLayout(page)
            self.orders = self.make_table(["ID", "Пользователь", "Статус", "Адрес"])
            self.orders.setColumnWidth(0, 55)
            self.orders.setColumnWidth(3, 380)
            orders.addWidget(self.orders)
            if role == "admin":
                self.add_actions(orders, self.orders, "заказ", self.edit_order, self.delete_order)
            self.load_orders()

    def make_table(self, headers):
        table = QTableWidget(0, len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        table.verticalHeader().hide()
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setSelectionMode(QAbstractItemView.SingleSelection)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        return table

    def add_actions(self, layout, table, title, edit, delete):
        buttons = QHBoxLayout()
        add = QPushButton("Добавить " + title)
        change = QPushButton("Изменить")
        remove = QPushButton("Удалить")
        add.clicked.connect(lambda: edit(None))
        change.clicked.connect(lambda: self.use_selected(table, edit))
        remove.clicked.connect(lambda: self.use_selected(table, delete))
        table.cellDoubleClicked.connect(lambda row, col: edit(table.item(row, 0).data(Qt.UserRole)))
        buttons.addWidget(add)
        buttons.addWidget(change)
        buttons.addWidget(remove)
        buttons.addStretch()
        layout.addLayout(buttons)

    def use_selected(self, table, action):
        row = table.currentRow()
        if row < 0:
            QMessageBox.information(self, "Выбор", "Сначала выберите строку")
            return
        action(table.item(row, 0).data(Qt.UserRole))

    def load_products(self):
        books = self.database.rows("""SELECT p.id, p.title, c.name, p.price, p.stock,
            p.discount, p.image_path FROM products p
            LEFT JOIN categories c ON c.id=p.category_id ORDER BY p.id""")
        if self.role in ("manager", "admin"):
            text = self.search.text().strip().casefold()
            low, high = [(0, 101), (0, 13), (13, 17), (17, 101)][self.discount.currentIndex()]
            books = [book for book in books if text in book[1].casefold() and low <= book[5] < high]
            if self.sort.currentIndex() != 0:
                books.sort(key=lambda book: book[3], reverse=self.sort.currentIndex() == 2)

        self.products.setRowCount(0)
        data = self.database.folder / "data"
        for row, (number, title, category, price, stock, discount, image) in enumerate(books):
            self.products.insertRow(row)
            photo = QPixmap(str(data / image)) if image else QPixmap()
            if photo.isNull():
                photo = QPixmap(str(data / "picture.png"))
            values = ["", title, category, f"{price:.2f}", str(stock), f"{discount:g}%"]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                if column == 0:
                    item.setData(Qt.UserRole, number)
                    item.setData(Qt.DecorationRole, photo.scaled(62, 74, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                if stock == 0:
                    item.setBackground(QColor("#ffe1d8"))
                self.products.setItem(row, column, item)

    def edit_product(self, number):
        if ProductForm(self.database, number, self).exec():
            self.load_products()

    def delete_product(self, number):
        if self.database.rows("SELECT id FROM orders WHERE product_id=:id", id=number):
            QMessageBox.warning(self, "Удаление", "Этот товар есть в заказе. Удалить его нельзя.")
            return
        if QMessageBox.question(self, "Удаление", "Удалить товар?") == QMessageBox.Yes:
            if self.database.query("DELETE FROM products WHERE id=:id", id=number) is not None:
                self.load_products()

    def load_orders(self):
        rows = self.database.rows("""SELECT o.id, u.full_name, o.status, o.address
            FROM orders o JOIN users u ON u.id=o.user_id ORDER BY o.id""")
        self.orders.setRowCount(0)
        for row, order in enumerate(rows):
            self.orders.insertRow(row)
            for column, value in enumerate(order):
                item = QTableWidgetItem(str(value))
                if column == 0:
                    item.setData(Qt.UserRole, order[0])
                self.orders.setItem(row, column, item)

    def edit_order(self, number):
        if OrderForm(self.database, number, self).exec():
            self.load_orders()

    def delete_order(self, number):
        if QMessageBox.question(self, "Удаление", "Удалить заказ?") == QMessageBox.Yes:
            if self.database.query("DELETE FROM orders WHERE id=:id", id=number) is not None:
                self.load_orders()


def main():
    app = QApplication(sys.argv)
    database = Database()
    style = Path(__file__).with_name("style.qss")
    app.setStyleSheet(style.read_text(encoding="utf-8"))
    if not database.open():
        return
    while True:
        login = LoginWindow(database)
        if not login.exec():
            break
        shop = ShopWindow(database, login.name, login.role)
        if not shop.exec():
            break
    database.db.close()


if __name__ == "__main__":
    main()
