import sys
from PySide6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget


class StyledButtons(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Стилизация кнопок")

        btn_one = QPushButton("Одна")
        btn_two = QPushButton("Две")
        btn_three = QPushButton("Три")

        btn_two.setStyleSheet("background-color: #ffcccc;")

        layout = QVBoxLayout(self)
        layout.addWidget(btn_one)
        layout.addWidget(btn_two)
        layout.addWidget(btn_three)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("""
        QPushButton { background-color: #e7ecf8; color: #1f2d4d; }
        QPushButton:hover { background-color: #d2ddf6; }
    """)
    window = StyledButtons()
    window.show()
    sys.exit(app.exec())