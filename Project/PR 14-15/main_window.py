import os
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPixmap
from PySide6.QtSql import QSqlQuery
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from order_form import OrderForm
from product_form import ProductForm


class MainWindow(QMainWindow):
    def __init__(self, db_manager, user_info: dict, login_window):
        super().__init__()
        self.db_manager = db_manager
        self.user_info = user_info
        self.login_window = login_window

        self.role_name = str(user_info.get("role", "Гость")).strip().lower()
        self.is_guest = self.role_name in ("гость", "guest")
        self.is_manager = self.role_name in ("менеджер", "manager")
        self.is_admin = self.role_name in ("администратор", "admin")

        self.product_form = None
        self.order_form = None

        self.init_ui()
        self.load_products()
        if not self.is_guest:
            self.load_orders()

    def init_ui(self):
        self.setWindowTitle("Книжный магазин")
        self.resize(1020, 660)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(12)

        top_bar = QHBoxLayout()
        app_title = QLabel("Книжный магазин")
        app_title.setObjectName("TitleLabel")
        top_bar.addWidget(app_title)
        top_bar.addStretch()

        full_name = self.user_info.get("full_name", "Гость")
        display_user = "Гость" if self.is_guest else f"{full_name} ({self.user_info.get('role')})"
        self.user_label = QLabel(display_user)
        self.user_label.setObjectName("UserLabel")
        top_bar.addWidget(self.user_label)

        self.logout_btn = QPushButton("Выйти")
        self.logout_btn.setObjectName("SecondaryButton")
        self.logout_btn.clicked.connect(self.handle_logout)
        top_bar.addWidget(self.logout_btn)

        main_layout.addLayout(top_bar)

        self.tabs = QTabWidget()
        self.products_tab = self._build_products_tab()
        self.tabs.addTab(self.products_tab, "Товары")

        if not self.is_guest:
            self.orders_tab = self._build_orders_tab()
            self.tabs.addTab(self.orders_tab, "Заказы")
        else:
            self.tabs.tabBar().setVisible(False)

        main_layout.addWidget(self.tabs)

    def _build_products_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        if self.is_manager or self.is_admin:
            controls_layout = QHBoxLayout()
            controls_layout.setSpacing(10)

            self.search_input = QLineEdit()
            self.search_input.setPlaceholderText("Поиск по наименованию...")
            self.search_input.textChanged.connect(self.load_products)

            self.sort_combo = QComboBox()
            self.sort_combo.addItem("Сортировка: по умолчанию", "default")
            self.sort_combo.addItem("Цена: по возрастанию", "price_asc")
            self.sort_combo.addItem("Цена: по убыванию", "price_desc")
            self.sort_combo.addItem("Количество: по возрастанию", "stock_asc")
            self.sort_combo.addItem("Количество: по убыванию", "stock_desc")
            self.sort_combo.addItem("Скидка: по возрастанию", "discount_asc")
            self.sort_combo.addItem("Скидка: по убыванию", "discount_desc")
            self.sort_combo.currentIndexChanged.connect(self.load_products)

            self.discount_combo = QComboBox()
            self.discount_combo.addItem("Все диапазоны", "all")
            self.discount_combo.addItem("0–12,99%", "0_12")
            self.discount_combo.addItem("13–24,99%", "13_24")
            self.discount_combo.addItem("25% и более", "25_plus")
            self.discount_combo.currentIndexChanged.connect(self.load_products)

            controls_layout.addWidget(self.search_input, 2)
            controls_layout.addWidget(self.sort_combo, 1)
            controls_layout.addWidget(self.discount_combo, 1)
            layout.addLayout(controls_layout)

        self.products_table = QTableWidget()
        self.products_table.setColumnCount(6)
        self.products_table.setHorizontalHeaderLabels(
            ["Фото", "Наименование", "Категория", "Цена", "Количество", "Скидка"]
        )
        self.products_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.products_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.products_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.products_table.verticalHeader().setVisible(False)
        self.products_table.verticalHeader().setDefaultSectionSize(68)

        header = self.products_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.products_table.setColumnWidth(0, 80)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)

        if self.is_admin:
            self.products_table.cellDoubleClicked.connect(self.open_edit_product_form)

        layout.addWidget(self.products_table)

        if self.is_admin:
            admin_bar = QHBoxLayout()
            admin_bar.addStretch()

            self.add_product_btn = QPushButton("Добавить товар")
            self.add_product_btn.clicked.connect(self.open_add_product_form)

            self.edit_product_btn = QPushButton("Изменить товар")
            self.edit_product_btn.clicked.connect(self.open_edit_product_form)

            self.delete_product_btn = QPushButton("Удалить товар")
            self.delete_product_btn.setObjectName("DangerButton")
            self.delete_product_btn.clicked.connect(self.delete_selected_product)

            admin_bar.addWidget(self.add_product_btn)
            admin_bar.addWidget(self.edit_product_btn)
            admin_bar.addWidget(self.delete_product_btn)
            layout.addLayout(admin_bar)

        return tab

    def _build_orders_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(5)
        self.orders_table.setHorizontalHeaderLabels(
            ["ID", "Пользователь", "Статус", "Адрес", "Дата заказа"]
        )
        self.orders_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.orders_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.orders_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.orders_table.verticalHeader().setVisible(False)

        header = self.orders_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)

        if self.is_admin:
            self.orders_table.cellDoubleClicked.connect(self.open_edit_order_form)

        layout.addWidget(self.orders_table)

        if self.is_admin:
            order_bar = QHBoxLayout()
            order_bar.addStretch()

            self.add_order_btn = QPushButton("Добавить заказ")
            self.add_order_btn.clicked.connect(self.open_add_order_form)

            self.edit_order_btn = QPushButton("Изменить заказ")
            self.edit_order_btn.clicked.connect(self.open_edit_order_form)

            self.delete_order_btn = QPushButton("Удалить заказ")
            self.delete_order_btn.setObjectName("DangerButton")
            self.delete_order_btn.clicked.connect(self.delete_selected_order)

            order_bar.addWidget(self.add_order_btn)
            order_bar.addWidget(self.edit_order_btn)
            order_bar.addWidget(self.delete_order_btn)
            layout.addLayout(order_bar)

        return tab

    def _resolve_pixmap(self, image_path: str) -> QPixmap:
        candidates = []
        if image_path:
            candidates.extend(
                [
                    image_path,
                    os.path.join("images", image_path),
                    os.path.join("data", image_path),
                ]
            )
        candidates.append("picture.png")

        for path in candidates:
            if path and os.path.exists(path):
                pix = QPixmap(path)
                if not pix.isNull():
                    return pix.scaled(
                        58,
                        58,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )

        fallback = QPixmap(58, 58)
        fallback.fill(QColor("#CBD5E1"))
        return fallback

    def load_products(self):
        sql = """
            SELECT p.id, p.title, COALESCE(c.name, 'Без категории'), p.price, p.stock, p.discount, p.image_path
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            WHERE 1 = 1
        """

        discount_mode = "all"
        sort_mode = "default"
        search_text = ""

        if self.is_manager or self.is_admin:
            search_text = self.search_input.text().strip().casefold()
            sort_mode = self.sort_combo.currentData()
            discount_mode = self.discount_combo.currentData()

        if discount_mode == "0_12":
            sql += " AND p.discount >= :min_disc AND p.discount < :max_disc"
        elif discount_mode == "13_24":
            sql += " AND p.discount >= :min_disc AND p.discount < :max_disc"
        elif discount_mode == "25_plus":
            sql += " AND p.discount >= :min_disc"

        order_map = {
            "default": " ORDER BY p.id ASC",
            "price_asc": " ORDER BY p.price ASC",
            "price_desc": " ORDER BY p.price DESC",
            "stock_asc": " ORDER BY p.stock ASC",
            "stock_desc": " ORDER BY p.stock DESC",
            "discount_asc": " ORDER BY p.discount ASC",
            "discount_desc": " ORDER BY p.discount DESC",
        }
        sql += order_map.get(sort_mode, " ORDER BY p.id ASC") + ";"

        query = QSqlQuery(self.db_manager.db)
        query.prepare(sql)

        if discount_mode == "0_12":
            query.bindValue(":min_disc", 0.0)
            query.bindValue(":max_disc", 13.0)
        elif discount_mode == "13_24":
            query.bindValue(":min_disc", 13.0)
            query.bindValue(":max_disc", 25.0)
        elif discount_mode == "25_plus":
            query.bindValue(":min_disc", 25.0)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить товары:\n{query.lastError().text()}",
            )
            return

        rows = []
        while query.next():
            title = str(query.value(1))
            if search_text and search_text not in title.casefold():
                continue
            rows.append(
                (
                    int(query.value(0)),
                    title,
                    str(query.value(2)),
                    float(query.value(3)),
                    int(query.value(4)),
                    float(query.value(5)),
                    str(query.value(6) or ""),
                )
            )

        self.products_table.setRowCount(len(rows))
        for row_idx, (prod_id, title, category, price, stock, discount, img_path) in enumerate(rows):
            img_label = QLabel()
            img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            img_label.setPixmap(self._resolve_pixmap(img_path))
            img_label.setStyleSheet("background: transparent;")
            self.products_table.setCellWidget(row_idx, 0, img_label)

            title_item = QTableWidgetItem(title)
            title_item.setData(Qt.ItemDataRole.UserRole, prod_id)

            cat_item = QTableWidgetItem(category)
            price_item = QTableWidgetItem(f"{price:.2f} ₽")
            stock_item = QTableWidgetItem(str(stock))
            discount_item = QTableWidgetItem(f"{discount:.2f}%")

            items = [title_item, cat_item, price_item, stock_item, discount_item]
            for col_offset, item in enumerate(items, start=1):
                if stock == 0:
                    item.setBackground(QColor("#FADBD8"))
                    item.setForeground(QColor("#78281F"))
                self.products_table.setItem(row_idx, col_offset, item)

            if stock == 0:
                img_label.setStyleSheet("background-color: #FADBD8;")

    def _get_selected_product_id(self):
        row = self.products_table.currentRow()
        if row < 0:
            return None
        item = self.products_table.item(row, 1)
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def open_add_product_form(self):
        if self.product_form is not None and self.product_form.isVisible():
            self.product_form.raise_()
            self.product_form.activateWindow()
            QMessageBox.information(self, "Форма уже открыта", "Сначала закройте текущее окно товара.")
            return

        self.product_form = ProductForm(self.db_manager, product_id=None, parent=self)
        self.product_form.saved.connect(self.load_products)
        self.product_form.finished.connect(self._clear_product_form_ref)
        self.product_form.show()

    def open_edit_product_form(self, *_args):
        if self.product_form is not None and self.product_form.isVisible():
            self.product_form.raise_()
            self.product_form.activateWindow()
            QMessageBox.information(self, "Форма уже открыта", "Сначала закройте текущее окно товара.")
            return

        product_id = self._get_selected_product_id()
        if product_id is None:
            QMessageBox.warning(self, "Внимание", "Выберите товар в таблице.")
            return

        self.product_form = ProductForm(self.db_manager, product_id=product_id, parent=self)
        self.product_form.saved.connect(self.load_products)
        self.product_form.finished.connect(self._clear_product_form_ref)
        self.product_form.show()

    def _clear_product_form_ref(self):
        self.product_form = None

    def _is_product_in_orders(self, product_id: int) -> bool:
        query = QSqlQuery(self.db_manager.db)
        query.prepare("SELECT COUNT(*) FROM orders WHERE product_id = :product_id;")
        query.bindValue(":product_id", product_id)
        if query.exec() and query.next() and int(query.value(0)) > 0:
            return True

        check_items = QSqlQuery(self.db_manager.db)
        check_items.prepare("SELECT COUNT(*) FROM order_items WHERE product_id = :product_id;")
        check_items.bindValue(":product_id", product_id)
        if check_items.exec() and check_items.next() and int(check_items.value(0)) > 0:
            return True

        return False

    def delete_selected_product(self):
        product_id = self._get_selected_product_id()
        if product_id is None:
            QMessageBox.warning(self, "Внимание", "Выберите товар для удаления.")
            return

        if self._is_product_in_orders(product_id):
            QMessageBox.warning(
                self,
                "Удаление невозможно",
                "Этот товар присутствует в одном или нескольких заказах и не может быть удалён.",
            )
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение удаления",
            "Вы действительно хотите удалить выбранный товар?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        query = QSqlQuery(self.db_manager.db)
        query.prepare("DELETE FROM products WHERE id = :id;")
        query.bindValue(":id", product_id)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка удаления",
                f"Не удалось удалить товар:\n{query.lastError().text()}",
            )
            return

        self.load_products()

    def load_orders(self):
        query = QSqlQuery(self.db_manager.db)
        sql = """
            SELECT o.id, COALESCE(u.full_name, 'Неизвестный'), o.status, o.address, COALESCE(o.order_date, '')
            FROM orders o
            LEFT JOIN users u ON o.user_id = u.id
            ORDER BY o.id ASC;
        """
        if not query.exec(sql):
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить заказы:\n{query.lastError().text()}",
            )
            return

        rows = []
        while query.next():
            rows.append(
                (
                    int(query.value(0)),
                    str(query.value(1)),
                    str(query.value(2)),
                    str(query.value(3)),
                    str(query.value(4)),
                )
            )

        self.orders_table.setRowCount(len(rows))
        for row_idx, (order_id, user_name, status, address, order_date) in enumerate(rows):
            id_item = QTableWidgetItem(str(order_id))
            id_item.setData(Qt.ItemDataRole.UserRole, order_id)

            self.orders_table.setItem(row_idx, 0, id_item)
            self.orders_table.setItem(row_idx, 1, QTableWidgetItem(user_name))
            self.orders_table.setItem(row_idx, 2, QTableWidgetItem(status))
            self.orders_table.setItem(row_idx, 3, QTableWidgetItem(address))
            self.orders_table.setItem(row_idx, 4, QTableWidgetItem(order_date))

    def _get_selected_order_id(self):
        row = self.orders_table.currentRow()
        if row < 0:
            return None
        item = self.orders_table.item(row, 0)
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def open_add_order_form(self):
        if self.order_form is not None and self.order_form.isVisible():
            self.order_form.raise_()
            self.order_form.activateWindow()
            QMessageBox.information(self, "Форма уже открыта", "Сначала закройте текущее окно заказа.")
            return

        self.order_form = OrderForm(self.db_manager, order_id=None, parent=self)
        self.order_form.saved.connect(self.load_orders)
        self.order_form.finished.connect(self._clear_order_form_ref)
        self.order_form.show()

    def open_edit_order_form(self, *_args):
        if self.order_form is not None and self.order_form.isVisible():
            self.order_form.raise_()
            self.order_form.activateWindow()
            QMessageBox.information(self, "Форма уже открыта", "Сначала закройте текущее окно заказа.")
            return

        order_id = self._get_selected_order_id()
        if order_id is None:
            QMessageBox.warning(self, "Внимание", "Выберите заказ в таблице.")
            return

        self.order_form = OrderForm(self.db_manager, order_id=order_id, parent=self)
        self.order_form.saved.connect(self.load_orders)
        self.order_form.finished.connect(self._clear_order_form_ref)
        self.order_form.show()

    def _clear_order_form_ref(self):
        self.order_form = None

    def delete_selected_order(self):
        order_id = self._get_selected_order_id()
        if order_id is None:
            QMessageBox.warning(self, "Внимание", "Выберите заказ для удаления.")
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение удаления",
            f"Удалить заказ №{order_id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        query = QSqlQuery(self.db_manager.db)
        query.prepare("DELETE FROM orders WHERE id = :id;")
        query.bindValue(":id", order_id)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка удаления",
                f"Не удалось удалить заказ:\n{query.lastError().text()}",
            )
            return

        self.load_orders()

    def handle_logout(self):
        if self.product_form is not None:
            self.product_form.close()
        if self.order_form is not None:
            self.order_form.close()
        self.user_info = {}
        self.close()
        self.login_window.show()
