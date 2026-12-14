from PySide6.QtCore import Qt
from PySide6.QtSql import QSqlQuery
from PySide6.QtWidgets import (
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from main_window import MainWindow


class LoginWindow(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.main_window = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Вход в систему — Книжный магазин")
        self.setFixedSize(400, 260)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        title = QLabel("Авторизация")
        title.setObjectName("TitleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        form_layout = QFormLayout()
        form_layout.setSpacing(12)

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Введите логин")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Введите пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        form_layout.addRow("Логин:", self.login_input)
        form_layout.addRow("Пароль:", self.password_input)
        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        self.login_btn = QPushButton("Войти")
        self.login_btn.clicked.connect(self.handle_login)

        self.guest_btn = QPushButton("Войти как гость")
        self.guest_btn.setObjectName("SecondaryButton")
        self.guest_btn.clicked.connect(self.handle_guest_login)

        btn_layout.addWidget(self.login_btn)
        btn_layout.addWidget(self.guest_btn)
        layout.addLayout(btn_layout)

        self.password_input.returnPressed.connect(self.handle_login)

    def handle_login(self):
        login = self.login_input.text().strip()
        password = self.password_input.text().strip()

        if not login or not password:
            QMessageBox.warning(self, "Предупреждение", "Заполните оба поля: «Логин» и «Пароль».")
            return

        query = QSqlQuery(self.db_manager.db)
        query.prepare(
            """
            SELECT u.id, u.full_name, r.name
            FROM users u
            JOIN roles r ON u.role_id = r.id
            WHERE u.login = :login AND u.password = :password;
            """
        )
        query.bindValue(":login", login)
        query.bindValue(":password", password)

        if not query.exec():
            QMessageBox.critical(
                self,
                "Ошибка базы данных",
                f"Ошибка при проверке пользователя:\n{query.lastError().text()}",
            )
            return

        if query.next():
            user_info = {
                "id": query.value(0),
                "full_name": query.value(1),
                "role": query.value(2),
            }
            self.open_main_window(user_info)
        else:
            QMessageBox.warning(self, "Ошибка входа", "Неверный логин или пароль.")

    def handle_guest_login(self):
        user_info = {
            "id": None,
            "full_name": "Гость",
            "role": "Гость",
        }
        self.open_main_window(user_info)

    def open_main_window(self, user_info: dict):
        self.password_input.clear()
        self.main_window = MainWindow(self.db_manager, user_info, self)
        self.main_window.show()
        self.hide()
