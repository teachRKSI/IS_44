import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QDialog
from ui_task2 import Ui_Dialog


class ConfirmDialog(QDialog, Ui_Dialog):
    def init(self):
        super().init()
        self.setupUi(self)
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.on_reject)

    @Slot()
    def on_accept(self):
        print("Файл удален")
        self.accept()

    @Slot()
    def on_reject(self):
        print("Удаление отменено")
        self.reject()


if name == "main":
    app = QApplication(sys.argv)
    dialog = ConfirmDialog()
    dialog.show()
    sys.exit(app.exec())