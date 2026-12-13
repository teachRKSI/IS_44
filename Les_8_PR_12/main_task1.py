import sys
from PySide6.QtWidgets import QApplication, QWidget
from ui_task1 import Ui_Form


class MainWindow(QWidget, Ui_Form):
    def init(self):
        super().init()
        self.setupUi(self)


if name == "main":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())