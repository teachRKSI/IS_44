import os
from PySide6.QtCore import Signal
from PySide6.QtSql import QSqlQuery
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)


class ProductForm(QDialog):
    saved = Signal()

    def __init__(self, db_manager, product_id=None, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.product_id = product_id
        self.init_ui()
        self.load_categories()
        if self.product_id is not None:
            self.load_product_data()

    def init_ui(self):
        is_edit = self.product_id is not None
        self.setWindowTitle("Редактирование товара" if is_edit else "Добавление товара")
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

        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("Введите наименование книги")
        form_layout.addRow("Наименование:", self.title_edit)

        self.category_combo = QComboBox()
        form_layout.addRow("Категория:", self.category_combo)

        self.price_spin = QDoubleSpinBox()
        self.price_spin.setRange(-999999.99, 999999.99)
        self.price_spin.setDecimals(2)
        self.price_spin.setSuffix(" ₽")
        form_layout.addRow("Цена:", self.price_spin)

        self.stock_spin = QSpinBox()
        self.stock_spin.setRange(-999999, 999999)
        self.stock_spin.setSuffix(" шт.")
        form_layout.addRow("Количество:", self.stock_spin)

        self.discount_spin = QDoubleSpinBox()
        self.discount_spin.setRange(0.0, 100.0)
        self.discount_spin.setDecimals(2)
        self.discount_spin.setSuffix(" %")
        form_layout.addRow("Скидка:", self.discount_spin)

        image_layout = QHBoxLayout()
        self.image_edit = QLineEdit()
        self.image_edit.setPlaceholderText("Путь к изображению (необязательно)")
        self.browse_btn = QPushButton("Обзор...")
        self.browse_btn.setObjectName("SecondaryButton")
        self.browse_btn.clicked.connect(self.choose_image)
        image_layout.addWidget(self.image_edit)
        image_layout.addWidget(self.browse_btn)
        form_layout.addRow("Фото:", image_layout)

        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.save_btn = QPushButton("Сохранить")
        self.save_btn.clicked.connect(self.save_product)

        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.setObjectName("SecondaryButton")
        self.cancel_btn.clicked.connect(self.close)

        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        layout.addLayout(btn_layout)

    def load_categories(self):
        self.category_combo.clear()
        query = QSqlQuery(self.db_manager.db)
        if not query.exec("SELECT id, name FROM categories ORDER BY name;"):
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить категории:\n{query.lastError().text()}",
            )
            return

        while query.next():
            cat_id = query.value(0)
            cat_name = query.value(1)
            self.category_combo.addItem(cat_name, cat_id)

    def load_product_data(self):
        query = QSqlQuery(self.db_manager.db)
        query.prepare(
            """
            SELECT id, title, category_id, price, stock, discount, image_path
            FROM products
            WHERE id = :id;
            """
        )
        query.bindValue(":id", self.product_id)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Не удалось загрузить данные товара:\n{query.lastError().text()}",
            )
            return

        if query.next():
            self.id_edit.setText(str(query.value(0)))
            self.title_edit.setText(str(query.value(1)))
            cat_id = query.value(2)
            idx = self.category_combo.findData(cat_id)
            if idx >= 0:
                self.category_combo.setCurrentIndex(idx)
            self.price_spin.setValue(float(query.value(3)))
            self.stock_spin.setValue(int(query.value(4)))
            self.discount_spin.setValue(float(query.value(5)))
            self.image_edit.setText(str(query.value(6) or ""))

    def choose_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите изображение товара",
            "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.webp)",
        )
        if file_path:
            try:
                rel_path = os.path.relpath(file_path, os.getcwd())
                if not rel_path.startswith(".."):
                    file_path = rel_path
            except ValueError:
                pass
            self.image_edit.setText(file_path)

    def save_product(self):
        title = self.title_edit.text().strip()
        price = self.price_spin.value()
        stock = self.stock_spin.value()
        discount = self.discount_spin.value()
        image_path = self.image_edit.text().strip()
        category_id = self.category_combo.currentData()

        if not title:
            QMessageBox.warning(self, "Ошибка ввода", "Название товара не может быть пустым.")
            return

        if category_id is None:
            QMessageBox.warning(self, "Ошибка ввода", "Выберите категорию товара.")
            return

        if price < 0:
            QMessageBox.warning(self, "Ошибка ввода", "Цена не может быть отрицательной.")
            return

        if stock < 0:
            QMessageBox.warning(self, "Ошибка ввода", "Количество не может быть отрицательным.")
            return

        query = QSqlQuery(self.db_manager.db)
        if self.product_id is None:
            query.prepare(
                """
                INSERT INTO products (title, category_id, price, stock, discount, image_path)
                VALUES (:title, :category_id, :price, :stock, :discount, :image_path);
                """
            )
        else:
            query.prepare(
                """
                UPDATE products
                SET title = :title,
                    category_id = :category_id,
                    price = :price,
                    stock = :stock,
                    discount = :discount,
                    image_path = :image_path
                WHERE id = :id;
                """
            )
            query.bindValue(":id", self.product_id)

        query.bindValue(":title", title)
        query.bindValue(":category_id", category_id)
        query.bindValue(":price", price)
        query.bindValue(":stock", stock)
        query.bindValue(":discount", discount)
        query.bindValue(":image_path", image_path)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка сохранения",
                f"Не удалось сохранить товар:\n{query.lastError().text()}",
            )
            return

        self.saved.emit()
        self.accept()
