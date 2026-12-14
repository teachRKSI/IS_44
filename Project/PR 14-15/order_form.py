from PySide6.QtCore import QDate, Signal
from PySide6.QtSql import QSqlQuery
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)


class OrderForm(QDialog):
    saved = Signal()

    STATUSES = ["Новый", "В работе", "Выполнен", "Отменён"]

    def __init__(self, db_manager, order_id=None, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.order_id = order_id
        self.init_ui()
        self.load_users()
        self.load_products()
        if self.order_id is not None:
            self.load_order_data()

    def init_ui(self):
        is_edit = self.order_id is not None
        self.setWindowTitle("Редактирование заказа" if is_edit else "Новый заказ")
        self.setMinimumWidth(440)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        form_layout = QFormLayout()
        form_layout.setSpacing(10)

        self.id_label = QLabel("ID:")
        self.id_edit = QLineEdit()
        self.id_edit.setReadOnly(True)
        if not is_edit:
            self.id_label.setVisible(False)
            self.id_edit.setVisible(False)
        form_layout.addRow(self.id_label, self.id_edit)

        self.user_combo = QComboBox()
        form_layout.addRow("Пользователь:", self.user_combo)

        self.status_combo = QComboBox()
        self.status_combo.addItems(self.STATUSES)
        form_layout.addRow("Статус:", self.status_combo)

        self.address_edit = QLineEdit()
        self.address_edit.setPlaceholderText("Введите адрес доставки")
        form_layout.addRow("Адрес:", self.address_edit)

        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        self.date_edit.setDate(QDate.currentDate())
        form_layout.addRow("Дата заказа:", self.date_edit)

        self.product_combo = QComboBox()
        form_layout.addRow("Товар (позиция):", self.product_combo)

        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.save_btn = QPushButton("Сохранить")
        self.save_btn.clicked.connect(self.save_order)

        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.setObjectName("SecondaryButton")
        self.cancel_btn.clicked.connect(self.close)

        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        layout.addLayout(btn_layout)

    def load_users(self):
        self.user_combo.clear()
        query = QSqlQuery(self.db_manager.db)
        if not query.exec("SELECT id, full_name, login FROM users ORDER BY full_name;"):
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить пользователей:\n{query.lastError().text()}",
            )
            return

        while query.next():
            user_id = query.value(0)
            full_name = query.value(1)
            login = query.value(2)
            self.user_combo.addItem(f"{full_name} ({login})", user_id)

    def load_products(self):
        self.product_combo.clear()
        self.product_combo.addItem("— Не указан —", None)
        query = QSqlQuery(self.db_manager.db)
        if not query.exec("SELECT id, title FROM products ORDER BY title;"):
            return

        while query.next():
            self.product_combo.addItem(query.value(1), query.value(0))

    def load_order_data(self):
        query = QSqlQuery(self.db_manager.db)
        query.prepare(
            """
            SELECT id, user_id, status, address, order_date, product_id
            FROM orders
            WHERE id = :id;
            """
        )
        query.bindValue(":id", self.order_id)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить заказ:\n{query.lastError().text()}",
            )
            return

        if query.next():
            self.id_edit.setText(str(query.value(0)))

            user_idx = self.user_combo.findData(query.value(1))
            if user_idx >= 0:
                self.user_combo.setCurrentIndex(user_idx)

            status_idx = self.status_combo.findText(str(query.value(2)))
            if status_idx >= 0:
                self.status_combo.setCurrentIndex(status_idx)

            self.address_edit.setText(str(query.value(3)))

            date_str = str(query.value(4) or "")
            parsed_date = QDate.fromString(date_str, "yyyy-MM-dd")
            if parsed_date.isValid():
                self.date_edit.setDate(parsed_date)

            prod_id = query.value(5)
            prod_idx = self.product_combo.findData(prod_id)
            if prod_idx >= 0:
                self.product_combo.setCurrentIndex(prod_idx)

    def save_order(self):
        user_id = self.user_combo.currentData()
        status = self.status_combo.currentText()
        address = self.address_edit.text().strip()
        order_date = self.date_edit.date().toString("yyyy-MM-dd")
        product_id = self.product_combo.currentData()

        if user_id is None:
            QMessageBox.warning(self, "Ошибка ввода", "Выберите пользователя.")
            return

        if not address:
            QMessageBox.warning(self, "Ошибка ввода", "Адрес заказа не может быть пустым.")
            return

        query = QSqlQuery(self.db_manager.db)
        if self.order_id is None:
            query.prepare(
                """
                INSERT INTO orders (user_id, status, address, order_date, product_id)
                VALUES (:user_id, :status, :address, :order_date, :product_id);
                """
            )
        else:
            query.prepare(
                """
                UPDATE orders
                SET user_id = :user_id,
                    status = :status,
                    address = :address,
                    order_date = :order_date,
                    product_id = :product_id
                WHERE id = :id;
                """
            )
            query.bindValue(":id", self.order_id)

        query.bindValue(":user_id", user_id)
        query.bindValue(":status", status)
        query.bindValue(":address", address)
        query.bindValue(":order_date", order_date)
        query.bindValue(":product_id", product_id)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка сохранения",
                f"Не удалось сохранить заказ:\n{query.lastError().text()}",
            )
            return

        self.saved.emit()
        self.accept()
