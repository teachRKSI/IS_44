import sys
from datetime import datetime
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                               QLabel, QLineEdit, QPushButton, QCheckBox)


class GreetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Привет!!!!!!!!!!!!!!!!!!!!!!")
        self.resize(300, 200)

        self.count = 0

        self.layout = QVBoxLayout(self)

        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Введите ваше имя")

        self.greet_button = QPushButton("Поздороваться")
        self.reset_button = QPushButton("Сбросить")

        self.label = QLabel("")

        self.layout.addWidget(self.edit)
        self.layout.addWidget(self.greet_button)
        self.layout.addWidget(self.reset_button)
        self.layout.addWidget(self.label)

        self.greet_button.clicked.connect(self.greet)
        self.reset_button.clicked.connect(self.reset)

    def greet(self):
        name = self.edit.text().strip()
        if not name:
            self.label.setText("Сначала введите имя")
            return
        self.count += 1
        self.label.setText(f"Привет, {name}! Это ваше {self.count}-е приветствие")

    def reset(self):
        self.count = 0
        self.edit.clear()
        self.label.clear()


class NicknameWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Генератор никнейма")
        self.resize(300, 250)

        self.layout = QVBoxLayout(self)

        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Введите имя")

        self.year_checkbox = QCheckBox("Добавить год")
        self.underscore_checkbox = QCheckBox("Добавить подчёркивание")

        self.button = QPushButton("Сгенерировать")
        self.label = QLabel("")

        self.layout.addWidget(self.edit)
        self.layout.addWidget(self.year_checkbox)
        self.layout.addWidget(self.underscore_checkbox)
        self.layout.addWidget(self.button)
        self.layout.addWidget(self.label)

        self.button.clicked.connect(self.generate)

    def generate(self):
        name = self.edit.text().strip()
        if not name:
            self.label.setText("Сначала введите имя")
            return

        add_year = self.year_checkbox.isChecked()
        add_underscore = self.underscore_checkbox.isChecked()

        nickname = name

        if add_year and add_underscore:
            nickname = f"{name}_{datetime.now().year}"
        elif add_year:
            nickname = f"{name}{datetime.now().year}"
        elif add_underscore:
            nickname = f"{name}_"

        self.label.setText(nickname)


def main():
    app = QApplication(sys.argv)
    window = GreetWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()