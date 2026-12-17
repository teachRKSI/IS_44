import sys
from PySide6.QtWidgets import QApplication, QWidget
from ui1 import Ui_Form


class MainWindow(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.btnStart.clicked.connect(lambda: print("Старт"))
        self.btnPause.clicked.connect(lambda: print("Пауза"))
        self.btnStop.clicked.connect(lambda: print("Стоп"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())