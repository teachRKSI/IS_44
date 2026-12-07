import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
)


class GreetingWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Счётчик приветствий")
        self.resize(450, 180)
        self.count = 0

        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Введите ваше имя")
        self.button = QPushButton("Поздороваться")
        self.label = QLabel("")
        self.label.setWordWrap(True)
        self.reset_button = QPushButton("Сбросить")

        self.main_layout = QVBoxLayout(self)
        self.main_layout.addWidget(self.edit)
        self.main_layout.addWidget(self.button)
        self.main_layout.addWidget(self.label)
        self.main_layout.addWidget(self.reset_button)

        self.button.clicked.connect(self.greet)
        self.reset_button.clicked.connect(self.reset)

    def greet(self):
        self.count += 1
        name = self.edit.text().strip()
        if not name:
            self.label.setText("Сначала введите имя")
        else:
            self.label.setText(
                f"Привет, {name}! Это ваше {self.count}-е приветствие"
            )

    def reset(self):
        self.count = 0
        self.edit.clear()
        self.label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GreetingWindow()
    window.show()
    sys.exit(app.exec())
