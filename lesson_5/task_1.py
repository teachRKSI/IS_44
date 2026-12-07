import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
)


class GreetingWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Приветствие")
        self.resize(450, 180)
        self.count = 0

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Введите ваше имя")
        self.greet_button = QPushButton("Поздороваться")
        self.result_label = QLabel("")
        self.result_label.setWordWrap(True)
        self.reset_button = QPushButton("Сбросить")

        layout = QVBoxLayout()
        layout.addWidget(self.name_input)
        layout.addWidget(self.greet_button)
        layout.addWidget(self.result_label)
        layout.addWidget(self.reset_button)
        self.setLayout(layout)

        self.greet_button.clicked.connect(self.greet)
        self.reset_button.clicked.connect(self.reset)

    def greet(self):
        self.count += 1
        name = self.name_input.text().strip()
        if not name:
            self.result_label.setText("Сначала введите имя")
        else:
            self.result_label.setText(
                f"Привет, {name}! Это ваше {self.count}-е приветствие"
            )

    def reset(self):
        self.count = 0
        self.name_input.clear()
        self.result_label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GreetingWindow()
    window.show()
    sys.exit(app.exec())
