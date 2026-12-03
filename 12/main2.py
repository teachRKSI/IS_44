import second_part
import sys
from PySide6.QtWidgets import QWidget, QApplication
from PySide6.QtCore import Slot

class MainWindow(second_part.Ui_Dialog, QWidget):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.buttonBox.accepted.connect(self.Ok)
        self.buttonBox.rejected.connect(self.Cancel)

    @Slot()
    def Ok(self):
        print("Файл удалён")

    @Slot()
    def Cancel(self):
        print("Удаление отменено")
    
if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())