import sys
from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (QApplication, QWidget, QMainWindow, QVBoxLayout,
                               QHBoxLayout, QLabel, QLineEdit, QPushButton,
                               QFormLayout, QTableWidget, QTableWidgetItem)


class CounterWidget(QWidget):
    countChanged = Signal(int)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Счётчик нажатий")
        self.resize(300, 150)

        self.count = 0

        self.layout = QVBoxLayout(self)

        self.label = QLabel("Нажатий: 0")
        self.button = QPushButton("Нажать")

        self.layout.addWidget(self.label)
        self.layout.addWidget(self.button)

        self.button.clicked.connect(self.on_click)
        self.countChanged.connect(self.update_label)

    @Slot()
    def on_click(self):
        self.count += 1
        self.countChanged.emit(self.count)

    @Slot(int)
    def update_label(self, value):
        self.label.setText(f"Нажатий: {value}")


class MouseReporter(QWidget):
    mouseButtonPressed = Signal(Qt.MouseButton)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Кнопка мыши")
        self.resize(300, 150)

        self.layout = QVBoxLayout(self)

        self.label = QLabel("Нажмите кнопку мыши в окне")
        self.layout.addWidget(self.label)

        self.mouseButtonPressed.connect(self.on_mouse_button)

    def mousePressEvent(self, event):
        self.mouseButtonPressed.emit(event.button())

    @Slot(Qt.MouseButton)
    def on_mouse_button(self, button):
        if button == Qt.MouseButton.LeftButton:
            self.label.setText("Левая кнопка")
        elif button == Qt.MouseButton.RightButton:
            self.label.setText("Правая кнопка")
        else:
            self.label.setText("Другая кнопка")


class StyledButtons(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Стилизация кнопок")
        self.resize(300, 200)

        self.layout = QVBoxLayout(self)

        self.button_one = QPushButton("Одна")
        self.button_two = QPushButton("Две")
        self.button_three = QPushButton("Три")

        self.layout.addWidget(self.button_one)
        self.layout.addWidget(self.button_two)
        self.layout.addWidget(self.button_three)

        self.button_two.setStyleSheet("background-color: #ffcccc;")


class ColorTable(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QTableWidget: цвета")
        self.resize(600, 320)

        colors = [("Red", "#FF0000", "Красный"),
                  ("Green", "#00FF00", "Зелёный"),
                  ("Blue", "#0000FF", "Синий"),
                  ("Black", "#000000", "Чёрный"),
                  ("White", "#FFFFFF", "Белый"),
                  ("Electric Green", "#41CD52", "Ярко-зелёный"),
                  ("Dark Blue", "#222840", "Тёмно-синий"),
                  ("Yellow", "#F9E56d", "Жёлтый")]

        self.table = QTableWidget()
        self.table.setRowCount(len(colors))
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Name", "Hex Code", "Color", "Комментарий"])

        for i, (name, code, comment) in enumerate(colors):
            item_name = QTableWidgetItem(name)
            item_code = QTableWidgetItem(code)

            item_color = QTableWidgetItem()
            item_color.setBackground(QColor(code))

            item_comment = QTableWidgetItem(comment)

            self.table.setItem(i, 0, item_name)
            self.table.setItem(i, 1, item_code)
            self.table.setItem(i, 2, item_color)
            self.table.setItem(i, 3, item_comment)

        self.layout = QVBoxLayout(self)
        self.layout.addWidget(self.table)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Форма + таблица")
        self.resize(500, 400)

        self.filled_rows = 0

        central = QWidget()
        self.setCentralWidget(central)

        self.layout = QVBoxLayout(central)

        self.form = QFormLayout()
        self.name_edit = QLineEdit()
        self.city_edit = QLineEdit()
        self.form.addRow("Имя:", self.name_edit)
        self.form.addRow("Город:", self.city_edit)

        self.add_button = QPushButton("Добавить")

        self.table = QTableWidget()
        self.table.setRowCount(5)
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Имя", "Город"])

        self.layout.addLayout(self.form)
        self.layout.addWidget(self.add_button)
        self.layout.addWidget(self.table)

        self.add_button.clicked.connect(self.add_row)

        self.add_button.setStyleSheet("""
            QPushButton { background-color: #e7ecf8; color: #1f2d4d; }
            QPushButton:hover { background-color: #d2ddf6; }
        """)
        self.setStyleSheet("""
            QLineEdit { border: 1px solid #9aa8c7; padding: 4px; }
        """)

    @Slot()
    def add_row(self):
        if self.filled_rows >= 5:
            return

        name = self.name_edit.text().strip()
        city = self.city_edit.text().strip()

        if not name or not city:
            return

        self.table.setItem(self.filled_rows, 0, QTableWidgetItem(name))
        self.table.setItem(self.filled_rows, 1, QTableWidgetItem(city))
        self.filled_rows += 1

        self.name_edit.clear()
        self.city_edit.clear()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()