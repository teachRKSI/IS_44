import first_part
import sys
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Slot

class MainWindow(QWidget, first_part.Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.btnStart.clicked.connect(self.Start)
        self.btnPause.clicked.connect(self.Pause)
        self.btnStop.clicked.connect(self.Stop)

    @Slot()
    def Start(self):
        print("Нажата кнопка 'Старт'")

    @Slot()
    def Pause(self):
        print("Нажата кнопка 'Пауза'")

    @Slot()
    def Stop(self):
        print("Нажата кнопка 'Стоп'")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.show()

    sys.exit(app.exec())