import sys
from PySide6.QtCore import Signal, Slot
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget


class CounterWidget(QWidget):
    countChanged = Signal(int)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Счётчик нажатий")
        self.count = 0

        self.label = QLabel("Нажатий: 0")
        self.button = QPushButton("Нажать")

        self.button.clicked.connect(self.on_button_clicked)
        self.countChanged.connect(self.update_label)

        layout = QVBoxLayout(self)
        layout.addWidget(self.label)
        layout.addWidget(self.button)

    @Slot()
    def on_button_clicked(self):
        self.count += 1
        self.countChanged.emit(self.count)

    @Slot(int)
    def update_label(self, value: int):
        self.label.setText(f"Нажатий: {value}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CounterWidget()
    window.show()
    sys.exit(app.exec())