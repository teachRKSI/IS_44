from math import isfinite
from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QDialog, QFormLayout, QLineEdit, QComboBox, QLabel,
    QPushButton, QMessageBox, QDateEdit
)


class ProductForm(QDialog):
    def __init__(self, database, product_id, parent):
        super().__init__(parent)
        self.database = database
        self.product_id = product_id
        self.setWindowTitle("Карточка товара")
        self.setMinimumWidth(420)
        form = QFormLayout(self)
        if product_id is not None:
            form.addRow("ID", QLabel(str(product_id)))

        self.title = QLineEdit()
        self.category = QComboBox()
        for number, name in database.rows("SELECT id, name FROM categories"):
            self.category.addItem(name, number)
        self.price = QLineEdit()
        self.stock = QLineEdit()
        self.discount = QLineEdit("0")
        self.image = QLineEdit()
        self.image.setPlaceholderText("Например, images/dune.jpg")
        form.addRow("Название", self.title)
        form.addRow("Категория", self.category)
        form.addRow("Цена, ₽", self.price)
        form.addRow("Количество", self.stock)
        form.addRow("Скидка, %", self.discount)
        form.addRow("Путь к фото", self.image)
        save = QPushButton("Сохранить")
        form.addRow(save)
        save.clicked.connect(self.save)

        if product_id is not None:
            rows = database.rows("""SELECT title, category_id, price, stock, discount, image_path
                                    FROM products WHERE id = :id""", id=product_id)
            if not rows:
                save.setEnabled(False)
                return
            title, category, price, stock, discount, image = rows[0]
            self.title.setText(title)
            self.category.setCurrentIndex(self.category.findData(category))
            self.price.setText(str(price))
            self.stock.setText(str(stock))
            self.discount.setText(str(discount))
            self.image.setText(image)

    def save(self):
        title = self.title.text().strip()
        if not title or self.category.currentIndex() < 0:
            QMessageBox.warning(self, "Товар", "Укажите название и категорию")
            return
        try:
            price = float(self.price.text().replace(",", "."))
            stock = int(self.stock.text())
            discount = float(self.discount.text().replace(",", "."))
            if not isfinite(price) or price < 0 or not 0 <= stock <= 2147483647 or not 0 <= discount <= 100:
                raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Товар", "Цена и количество не могут быть отрицательными. "
                                "Количество должно быть целым, скидка — от 0 до 100%.")
            return

        values = dict(title=title, category=self.category.currentData(), price=price,
                      stock=stock, discount=discount, image=self.image.text().strip())
        if self.product_id is None:
            sql = """INSERT INTO products (title, category_id, price, stock, discount, image_path)
                     VALUES (:title, :category, :price, :stock, :discount, :image)"""
        else:
            sql = """UPDATE products SET title=:title, category_id=:category, price=:price,
                     stock=:stock, discount=:discount, image_path=:image WHERE id=:id"""
            values["id"] = self.product_id
        if self.database.query(sql, **values) is not None:
            self.accept()


class OrderForm(QDialog):
    def __init__(self, database, order_id, parent):
        super().__init__(parent)
        self.database = database
        self.order_id = order_id
        self.setWindowTitle("Заказ")
        self.setMinimumWidth(420)
        form = QFormLayout(self)
        self.user = QComboBox()
        self.product = QComboBox()
        for number, name in database.rows("SELECT id, full_name FROM users"):
            self.user.addItem(name, number)
        for number, title in database.rows("SELECT id, title FROM products"):
            self.product.addItem(title, number)
        self.status = QComboBox()
        self.status.addItems(["Новый", "В работе", "Выполнен", "Отменён"])
        self.address = QLineEdit()
        self.date = QDateEdit(QDate.currentDate())
        self.date.setCalendarPopup(True)
        self.date.setDisplayFormat("dd.MM.yyyy")
        form.addRow("Пользователь", self.user)
        form.addRow("Товар", self.product)
        form.addRow("Статус", self.status)
        form.addRow("Адрес", self.address)
        form.addRow("Дата заказа", self.date)
        save = QPushButton("Сохранить")
        form.addRow(save)
        save.clicked.connect(self.save)

        if order_id is not None:
            rows = database.rows("""SELECT user_id, product_id, status, address, order_date
                                    FROM orders WHERE id=:id""", id=order_id)
            if not rows:
                save.setEnabled(False)
                return
            user, product, status, address, date = rows[0]
            self.user.setCurrentIndex(self.user.findData(user))
            self.product.setCurrentIndex(self.product.findData(product))
            self.status.setCurrentText(status)
            self.address.setText(address)
            self.date.setDate(QDate.fromString(date, "yyyy-MM-dd"))

    def save(self):
        address = self.address.text().strip()
        if not address or self.user.currentIndex() < 0 or self.product.currentIndex() < 0:
            QMessageBox.warning(self, "Заказ", "Выберите пользователя, товар и укажите адрес")
            return
        values = dict(user=self.user.currentData(), product=self.product.currentData(),
                      status=self.status.currentText(), address=address,
                      date=self.date.date().toString("yyyy-MM-dd"))
        if self.order_id is None:
            sql = """INSERT INTO orders (user_id, product_id, status, address, order_date)
                     VALUES (:user, :product, :status, :address, :date)"""
        else:
            sql = """UPDATE orders SET user_id=:user, product_id=:product, status=:status,
                     address=:address, order_date=:date WHERE id=:id"""
            values["id"] = self.order_id
        if self.database.query(sql, **values) is not None:
            self.accept()
