import csv
import hashlib
import hmac
import sqlite3
import sys
from pathlib import Path

from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QColor, QBrush, QPixmap
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QTableWidget,
    QTableWidgetItem, QTabWidget, QComboBox, QSpinBox, QDoubleSpinBox,
    QDateEdit, QHeaderView, QAbstractItemView, QFileDialog, QGroupBox
)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DB_PATH = ROOT / "shop.db"
PLACEHOLDER = ROOT / "picture.png"


def password_matches(stored, entered):
    """Supports plain CSV passwords and sha256:<hex> values."""
    if stored.startswith("sha256:"):
        digest = hashlib.sha256(entered.encode("utf-8")).hexdigest()
        return hmac.compare_digest(stored[7:], digest)
    return hmac.compare_digest(stored, entered)


class Database:
    """One shared SQLite connection for the entire application."""
    def __init__(self, path=DB_PATH):
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.initialize()

    def initialize(self):
        cur = self.connection.cursor()
        cur.executescript("""
        CREATE TABLE IF NOT EXISTS roles(
            id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY, login TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL, full_name TEXT NOT NULL,
            role_id INTEGER NOT NULL REFERENCES roles(id)
        );
        CREATE TABLE IF NOT EXISTS categories(
            id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY, title TEXT NOT NULL,
            category_id INTEGER NOT NULL REFERENCES categories(id),
            price REAL NOT NULL CHECK(price >= 0),
            stock INTEGER NOT NULL CHECK(stock >= 0),
            discount REAL NOT NULL DEFAULT 0 CHECK(discount >= 0 AND discount <= 100),
            image_path TEXT
        );
        CREATE TABLE IF NOT EXISTS orders(
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id),
            status TEXT NOT NULL, address TEXT NOT NULL,
            order_date TEXT
        );
        CREATE TABLE IF NOT EXISTS order_items(
            id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
            product_id INTEGER NOT NULL REFERENCES products(id),
            quantity INTEGER NOT NULL DEFAULT 1 CHECK(quantity > 0)
        );
        """)
        self.connection.commit()
        self.import_csv("roles", ["id", "name"])
        self.import_csv("categories", ["id", "name"])
        self.import_csv("users", ["id", "login", "password", "full_name", "role_id"])
        self.import_csv("products", ["id", "title", "category_id", "price", "stock", "discount", "image_path"])
        self.import_csv("orders", ["id", "user_id", "status", "address"])
        self.connection.commit()

    def import_csv(self, table, columns):
        path = DATA / f"{table}.csv"
        if not path.exists():
            return
        with path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames:
                return
            available = set(reader.fieldnames)
            fields = [c for c in columns if c in available]
            if not fields:
                return
            placeholders = ",".join("?" for _ in fields)
            sql = f"INSERT OR IGNORE INTO {table} ({','.join(fields)}) VALUES ({placeholders})"
            for row in reader:
                values = [row.get(field, "") or None for field in fields]
                self.connection.execute(sql, values)

    def query(self, sql, params=()):
        return self.connection.execute(sql, params)

    def execute(self, sql, params=()):
        cur = self.connection.execute(sql, params)
        self.connection.commit()
        return cur

    def close(self):
        self.connection.close()


class LoginWindow(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.main_window = None
        self.setWindowTitle("Вход — Книжный магазин")
        self.setFixedSize(390, 240)
        layout = QVBoxLayout(self)
        heading = QLabel("Книжный магазин")
        heading.setObjectName("heading")
        heading.setAlignment(Qt.AlignCenter)
        layout.addWidget(heading)
        form = QFormLayout()
        self.login_edit = QLineEdit()
        self.login_edit.setPlaceholderText("Введите логин")
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Введите пароль")
        self.password_edit.setEchoMode(QLineEdit.Password)
        form.addRow("Логин:", self.login_edit)
        form.addRow("Пароль:", self.password_edit)
        layout.addLayout(form)
        buttons = QHBoxLayout()
        login_btn = QPushButton("Войти")
        guest_btn = QPushButton("Войти как гость")
        login_btn.clicked.connect(self.login)
        guest_btn.clicked.connect(self.guest_login)
        buttons.addWidget(login_btn)
        buttons.addWidget(guest_btn)
        layout.addLayout(buttons)
        self.password_edit.returnPressed.connect(self.login)

    def login(self):
        login = self.login_edit.text().strip()
        password = self.password_edit.text()
        if not login or not password:
            QMessageBox.warning(self, "Вход", "Заполните логин и пароль.")
            return
        try:
            user = self.db.query(
                """SELECT users.*, roles.name AS role_name
                   FROM users JOIN roles ON roles.id=users.role_id
                   WHERE users.login=?""", (login,)
            ).fetchone()
        except sqlite3.Error as exc:
            QMessageBox.critical(self, "Ошибка базы данных", str(exc))
            return
        if user is None or not password_matches(user["password"], password):
            QMessageBox.warning(self, "Ошибка входа", "Неверный логин или пароль.")
            return
        self.open_main(dict(user))

    def guest_login(self):
        self.open_main({"full_name": "Гость", "role_name": "guest", "id": None})

    def open_main(self, user):
        self.main_window = MainWindow(self.db, user, self)
        self.main_window.show()
        self.hide()


class ProductDialog(QDialog):
    def __init__(self, db, parent=None, product=None):
        super().__init__(parent)
        self.db = db
        self.product = product
        self.setWindowTitle("Карточка товара")
        self.setMinimumWidth(420)
        layout = QVBoxLayout(self)
        form = QFormLayout()
        self.id_label = QLabel(str(product["id"]) if product else "Будет назначен автоматически")
        self.title_edit = QLineEdit(product["title"] if product else "")
        self.category = QComboBox()
        self.categories = db.query("SELECT id,name FROM categories ORDER BY name").fetchall()
        for row in self.categories:
            self.category.addItem(row["name"], row["id"])
        self.price = QDoubleSpinBox()
        self.price.setRange(-100000000, 100000000)
        self.price.setDecimals(2)
        self.stock = QSpinBox()
        self.stock.setRange(-1000000, 1000000)
        self.discount = QDoubleSpinBox()
        self.discount.setRange(0, 100)
        self.discount.setSuffix("%")
        self.image_edit = QLineEdit(product["image_path"] or "" if product else "")
        browse = QPushButton("Обзор…")
        browse.clicked.connect(self.choose_image)
        image_row = QHBoxLayout()
        image_row.addWidget(self.image_edit)
        image_row.addWidget(browse)
        image_widget = QWidget()
        image_widget.setLayout(image_row)
        form.addRow("ID:", self.id_label)
        form.addRow("Наименование:", self.title_edit)
        form.addRow("Категория:", self.category)
        form.addRow("Цена:", self.price)
        form.addRow("Количество:", self.stock)
        form.addRow("Скидка:", self.discount)
        form.addRow("Изображение:", image_widget)
        layout.addLayout(form)
        buttons = QHBoxLayout()
        save = QPushButton("Сохранить")
        cancel = QPushButton("Отмена")
        save.clicked.connect(self.save)
        cancel.clicked.connect(self.reject)
        buttons.addWidget(save)
        buttons.addWidget(cancel)
        layout.addLayout(buttons)
        if product:
            idx = self.category.findData(product["category_id"])
            if idx >= 0:
                self.category.setCurrentIndex(idx)
            self.price.setValue(product["price"])
            self.stock.setValue(product["stock"])
            self.discount.setValue(product["discount"])

    def choose_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите изображение", str(ROOT),
                                               "Изображения (*.png *.jpg *.jpeg *.bmp)")
        if path:
            try:
                self.image_edit.setText(str(Path(path).relative_to(ROOT)))
            except ValueError:
                self.image_edit.setText(path)

    def save(self):
        title = self.title_edit.text().strip()
        if not title:
            QMessageBox.warning(self, "Проверка", "Название товара не может быть пустым.")
            return
        if self.price.value() < 0:
            QMessageBox.warning(self, "Проверка", "Цена не может быть отрицательной.")
            return
        if self.stock.value() < 0:
            QMessageBox.warning(self, "Проверка", "Количество не может быть отрицательным.")
            return
        if self.category.currentData() is None:
            QMessageBox.warning(self, "Проверка", "Сначала добавьте категорию.")
            return
        values = (title, self.category.currentData(), self.price.value(),
                  self.stock.value(), self.discount.value(), self.image_edit.text().strip())
        try:
            if self.product:
                self.db.execute("""UPDATE products SET title=?,category_id=?,price=?,
                    stock=?,discount=?,image_path=? WHERE id=?""", values + (self.product["id"],))
            else:
                self.db.execute("""INSERT INTO products(title,category_id,price,stock,discount,image_path)
                    VALUES(?,?,?,?,?,?)""", values)
            self.accept()
        except sqlite3.Error as exc:
            QMessageBox.critical(self, "Ошибка базы данных", str(exc))


class OrderDialog(QDialog):
    STATUSES = ["Новый", "В работе", "Выполнен", "Отменён"]

    def __init__(self, db, parent=None, order=None):
        super().__init__(parent)
        self.db = db
        self.order = order
        self.setWindowTitle("Карточка заказа")
        layout = QVBoxLayout(self)
        form = QFormLayout()
        self.user = QComboBox()
        users = db.query("SELECT id,login,full_name FROM users ORDER BY id").fetchall()
        for u in users:
            self.user.addItem(f'{u["full_name"]} ({u["login"]})', u["id"])
        self.status = QComboBox()
        self.status.addItems(self.STATUSES)
        self.address = QLineEdit()
        self.date = QDateEdit()
        self.date.setCalendarPopup(True)
        self.date.setDisplayFormat("dd.MM.yyyy")
        self.date.setDate(QDate.currentDate())
        form.addRow("Пользователь:", self.user)
        form.addRow("Статус:", self.status)
        form.addRow("Адрес:", self.address)
        form.addRow("Дата заказа:", self.date)
        layout.addLayout(form)
        buttons = QHBoxLayout()
        save, cancel = QPushButton("Сохранить"), QPushButton("Отмена")
        save.clicked.connect(self.save)
        cancel.clicked.connect(self.reject)
        buttons.addWidget(save)
        buttons.addWidget(cancel)
        layout.addLayout(buttons)
        if order:
            self.user.setCurrentIndex(max(0, self.user.findData(order["user_id"])))
            self.status.setCurrentText(order["status"])
            self.address.setText(order["address"])
            if order["order_date"]:
                d = QDate.fromString(order["order_date"], "yyyy-MM-dd")
                if d.isValid():
                    self.date.setDate(d)

    def save(self):
        if not self.address.text().strip():
            QMessageBox.warning(self, "Проверка", "Введите адрес.")
            return
        if self.user.currentData() is None:
            QMessageBox.warning(self, "Проверка", "Нет пользователей для заказа.")
            return
        values = (self.user.currentData(), self.status.currentText(),
                  self.address.text().strip(), self.date.date().toString("yyyy-MM-dd"))
        try:
            if self.order:
                self.db.execute("""UPDATE orders SET user_id=?,status=?,address=?,order_date=?
                                   WHERE id=?""", values + (self.order["id"],))
            else:
                self.db.execute("""INSERT INTO orders(user_id,status,address,order_date)
                                   VALUES(?,?,?,?)""", values)
            self.accept()
        except sqlite3.Error as exc:
            QMessageBox.critical(self, "Ошибка базы данных", str(exc))


class MainWindow(QMainWindow):
    def __init__(self, db, user, login_window):
        super().__init__()
        self.db = db
        self.user = user
        self.login_window = login_window
        self.role = user.get("role_name", "guest")
        self.product_dialog = None
        self.order_dialog = None
        self.setWindowTitle("Книжный магазин")
        self.resize(1100, 680)
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        top = QHBoxLayout()
        title = QLabel("Каталог книжного магазина")
        title.setObjectName("heading")
        top.addWidget(title)
        top.addStretch()
        top.addWidget(QLabel(user.get("full_name") or "Гость"))
        logout = QPushButton("Выйти")
        logout.clicked.connect(self.logout)
        top.addWidget(logout)
        root.addLayout(top)
        self.tabs = QTabWidget()
        root.addWidget(self.tabs)
        products_tab = QWidget()
        p_layout = QVBoxLayout(products_tab)
        if self.role in ("manager", "admin"):
            filters = QHBoxLayout()
            self.search = QLineEdit()
            self.search.setPlaceholderText("Поиск по названию…")
            self.search.textChanged.connect(self.refresh_products)
            self.sort = QComboBox()
            self.sort.addItem("Без сортировки", "p.id")
            self.sort.addItem("По названию", "p.title")
            self.sort.addItem("По цене ↑", "p.price ASC")
            self.sort.addItem("По цене ↓", "p.price DESC")
            self.sort.addItem("По количеству", "p.stock")
            self.sort.currentIndexChanged.connect(self.refresh_products)
            self.discount_filter = QComboBox()
            self.discount_filter.addItem("Все диапазоны", None)
            self.discount_filter.addItem("0–12,99%", (0, 12.99))
            self.discount_filter.addItem("13–16,99%", (13, 16.99))
            self.discount_filter.addItem("17–100%", (17, 100))
            self.discount_filter.currentIndexChanged.connect(self.refresh_products)
            filters.addWidget(self.search)
            filters.addWidget(self.sort)
            filters.addWidget(self.discount_filter)
            p_layout.addLayout(filters)
        self.product_table = QTableWidget(0, 7)
        self.product_table.setHorizontalHeaderLabels(
            ["Фото", "Наименование", "Категория", "Цена", "Количество", "Скидка", "ID"]
        )
        self.product_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.product_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.product_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.product_table.cellDoubleClicked.connect(self.edit_product)
        p_layout.addWidget(self.product_table)
        if self.role == "admin":
            buttons = QHBoxLayout()
            add, edit, delete = QPushButton("Добавить товар"), QPushButton("Изменить"), QPushButton("Удалить")
            add.clicked.connect(self.add_product)
            edit.clicked.connect(self.edit_selected_product)
            delete.clicked.connect(self.delete_product)
            buttons.addWidget(add)
            buttons.addWidget(edit)
            buttons.addWidget(delete)
            p_layout.addLayout(buttons)
        self.tabs.addTab(products_tab, "Товары")
        if self.role in ("manager", "admin"):
            orders_tab = QWidget()
            o_layout = QVBoxLayout(orders_tab)
            self.order_table = QTableWidget(0, 5)
            self.order_table.setHorizontalHeaderLabels(["ID", "Пользователь", "Статус", "Адрес", "Дата"])
            self.order_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
            self.order_table.setSelectionBehavior(QAbstractItemView.SelectRows)
            self.order_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
            o_layout.addWidget(self.order_table)
            if self.role == "admin":
                buttons = QHBoxLayout()
                add, edit, delete = QPushButton("Добавить заказ"), QPushButton("Изменить"), QPushButton("Удалить")
                add.clicked.connect(self.add_order)
                edit.clicked.connect(self.edit_order)
                delete.clicked.connect(self.delete_order)
                buttons.addWidget(add)
                buttons.addWidget(edit)
                buttons.addWidget(delete)
                o_layout.addLayout(buttons)
                self.order_table.cellDoubleClicked.connect(self.edit_order)
            self.tabs.addTab(orders_tab, "Заказы")
        self.refresh_products()
        if self.role in ("manager", "admin"):
            self.refresh_orders()

    def selected_id(self, table):
        row = table.currentRow()
        if row < 0:
            return None
        item = table.item(row, table.columnCount() - 1 if table is self.product_table else 0)
        return int(item.text()) if item else None

    def refresh_products(self):
        if not hasattr(self, "product_table"):
            return
        sql = """SELECT p.*, c.name AS category FROM products p
                 JOIN categories c ON c.id=p.category_id"""
        conditions, params = [], []
        if self.role in ("manager", "admin"):
            term = self.search.text().strip()
            if term:
                conditions.append("p.title LIKE ?")
                params.append(f"%{term}%")
            selected = self.discount_filter.currentData()
            if selected:
                conditions.append("p.discount BETWEEN ? AND ?")
                params.extend(selected)
        if conditions:
            sql += " WHERE " + " AND ".join(conditions)
        sort = self.sort.currentData() if self.role in ("manager", "admin") else "p.id"
        allowed = {"p.id", "p.title", "p.price ASC", "p.price DESC", "p.stock"}
        sql += " ORDER BY " + (sort if sort in allowed else "p.id")
        try:
            rows = self.db.query(sql, params).fetchall()
            self.product_table.setRowCount(len(rows))
            for r, product in enumerate(rows):
                image_label = QLabel()
                image_label.setAlignment(Qt.AlignCenter)
                image_path = Path(product["image_path"]) if product["image_path"] else PLACEHOLDER
                if not image_path.is_absolute():
                    image_path = ROOT / image_path
                if image_path.exists():
                    pix = QPixmap(str(image_path))
                    image_label.setPixmap(pix.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                else:
                    image_label.setText("Нет фото")
                self.product_table.setCellWidget(r, 0, image_label)
                values = [product["title"], product["category"], f'{product["price"]:.2f}',
                          str(product["stock"]), f'{product["discount"]:g}%', str(product["id"])]
                for c, value in enumerate(values, 1):
                    self.product_table.setItem(r, c, QTableWidgetItem(value))
                if product["stock"] == 0:
                    for c in range(7):
                        item = self.product_table.item(r, c)
                        if item:
                            item.setBackground(QBrush(QColor("#ffe0e0")))
                    image_label.setStyleSheet("background:#ffe0e0;")
        except sqlite3.Error as exc:
            QMessageBox.critical(self, "Ошибка базы данных", str(exc))

    def refresh_orders(self):
        rows = self.db.query("""SELECT o.*, u.full_name FROM orders o
                                JOIN users u ON u.id=o.user_id ORDER BY o.id""").fetchall()
        self.order_table.setRowCount(len(rows))
        for r, order in enumerate(rows):
            values = [str(order["id"]), order["full_name"], order["status"],
                      order["address"], order["order_date"] or ""]
            for c, value in enumerate(values):
                self.order_table.setItem(r, c, QTableWidgetItem(value))

    def add_product(self):
        if self.product_dialog and self.product_dialog.isVisible():
            self.product_dialog.raise_()
            self.product_dialog.activateWindow()
            return
        self.product_dialog = ProductDialog(self.db, self)
        self.product_dialog.finished.connect(lambda _: self.refresh_products())
        self.product_dialog.show()

    def edit_selected_product(self):
        row_id = self.selected_id(self.product_table)
        if row_id is not None:
            self.edit_product(self.product_table.currentRow(), 0)

    def edit_product(self, row, column):
        if self.role != "admin":
            return
        if self.product_dialog and self.product_dialog.isVisible():
            self.product_dialog.raise_()
            self.product_dialog.activateWindow()
            return
        item = self.product_table.item(row, 6)
        if not item:
            return
        product = self.db.query("SELECT * FROM products WHERE id=?", (int(item.text()),)).fetchone()
        if product:
            self.product_dialog = ProductDialog(self.db, self, product)
            self.product_dialog.finished.connect(lambda _: self.refresh_products())
            self.product_dialog.show()

    def delete_product(self):
        product_id = self.selected_id(self.product_table)
        if product_id is None:
            QMessageBox.information(self, "Удаление", "Выберите товар.")
            return
        try:
            used = self.db.query("SELECT 1 FROM order_items WHERE product_id=? LIMIT 1",
                                 (product_id,)).fetchone()
            if used:
                QMessageBox.warning(self, "Удаление", "Нельзя удалить товар: он присутствует в заказе.")
                return
            answer = QMessageBox.question(self, "Подтверждение", "Удалить выбранный товар?")
            if answer == QMessageBox.Yes:
                self.db.execute("DELETE FROM products WHERE id=?", (product_id,))
                self.refresh_products()
        except sqlite3.Error as exc:
            QMessageBox.critical(self, "Ошибка базы данных", str(exc))

    def add_order(self):
        if self.order_dialog and self.order_dialog.isVisible():
            self.order_dialog.raise_()
            self.order_dialog.activateWindow()
            return
        self.order_dialog = OrderDialog(self.db, self)
        self.order_dialog.finished.connect(lambda _: self.refresh_orders())
        self.order_dialog.show()

    def edit_order(self, *args):
        if self.role != "admin":
            return
        if self.order_dialog and self.order_dialog.isVisible():
            self.order_dialog.raise_()
            self.order_dialog.activateWindow()
            return
        order_id = self.selected_id(self.order_table)
        if order_id is None:
            return
        order = self.db.query("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
        if order:
            self.order_dialog = OrderDialog(self.db, self, order)
            self.order_dialog.finished.connect(lambda _: self.refresh_orders())
            self.order_dialog.show()

    def delete_order(self):
        order_id = self.selected_id(self.order_table)
        if order_id is None:
            QMessageBox.information(self, "Удаление", "Выберите заказ.")
            return
        answer = QMessageBox.question(self, "Подтверждение", "Удалить выбранный заказ?")
        if answer == QMessageBox.Yes:
            try:
                self.db.execute("DELETE FROM orders WHERE id=?", (order_id,))
                self.refresh_orders()
            except sqlite3.Error as exc:
                QMessageBox.critical(self, "Ошибка базы данных", str(exc))

    def logout(self):
        self.close()
        self.login_window.login_edit.clear()
        self.login_window.password_edit.clear()
        self.login_window.show()
        self.login_window.activateWindow()

    def closeEvent(self, event):
        if self.login_window:
            self.login_window.close()
        event.accept()


def create_placeholder():
    if PLACEHOLDER.exists():
        return
    pix = QPixmap(100, 100)
    pix.fill(QColor("#e8edf2"))
    pix.save(str(PLACEHOLDER))


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet("""
        QWidget { font-family: Arial; font-size: 13px; }
        QMainWindow, QDialog, QWidget { background: #f5f7fa; color: #263445; }
        QLabel#heading { font-size: 21px; font-weight: bold; color: #234b70; padding: 8px; }
        QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit {
            background: white; border: 1px solid #bdc9d6; border-radius: 6px;
            padding: 7px; min-height: 20px;
        }
        QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QDateEdit:focus {
            border: 1px solid #3478b8;
        }
        QPushButton { background: #286da8; color: white; border: 0; border-radius: 6px;
                      padding: 8px 13px; min-height: 20px; }
        QPushButton:hover { background: #1d5688; }
        QPushButton:pressed { background: #16446e; }
        QTabBar::tab { background: #e2eaf2; padding: 9px 18px; margin-right: 3px; }
        QTabBar::tab:selected { background: #286da8; color: white; }
        QTableWidget { background: white; alternate-background-color: #f1f5f9;
                       gridline-color: #dce3ea; border: 1px solid #dce3ea; }
        QHeaderView::section { background: #e4ebf2; padding: 8px; border: 0; font-weight: bold; }
    """)
    try:
        db = Database()
    except sqlite3.Error as exc:
        QMessageBox.critical(None, "Ошибка открытия базы данных", str(exc))
        return 1
    create_placeholder()
    window = LoginWindow(db)
    window.show()
    result = app.exec()
    db.close()
    return result


if __name__ == "__main__":
    sys.exit(main())
