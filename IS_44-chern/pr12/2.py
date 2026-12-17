import sys
from PySide6.QtWidgets import QApplication, QDialog
from ui2 import Ui_Dialog


class ConfirmDialog(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.buttonBox.accepted.connect(self.on_ok)
        self.buttonBox.rejected.connect(self.on_cancel)

    def on_ok(self):
        print("Файл удален")
        self.accept()

    def on_cancel(self):
        print("Удаление отменено")
        self.reject()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = ConfirmDialog()
    dialog.exec()
    sys.exit(0)