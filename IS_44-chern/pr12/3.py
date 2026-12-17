import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui3 import Ui_MainWindow


class Calculator(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self._current = ""
        self._stored = None
        self._op = None
        self._just_evaluated = False

        self._connect_buttons()

    def _connect_buttons(self):
        for i in range(10):
            getattr(self, f"btn{i}").clicked.connect(
                lambda _, d=str(i): self._on_digit(d)
            )
        self.btnDot.clicked.connect(lambda: self._on_digit("."))

        self.btnPlus.clicked.connect(lambda: self._on_operator("+"))
        self.btnMinus.clicked.connect(lambda: self._on_operator("-"))
        self.btnMul.clicked.connect(lambda: self._on_operator("*"))
        self.btnDiv.clicked.connect(lambda: self._on_operator("/"))

        self.btnEq.clicked.connect(self._on_equals)
        self.btnClear.clicked.connect(self._on_clear)
        self.btnBack.clicked.connect(self._on_backspace)

        self.actionAbout.triggered.connect(self._on_about)

    def _update_display(self, text: str):
        self.display.setText(text)

    def _display_text(self) -> str:
        return self.display.text()

    # obrab
    def _on_digit(self, ch: str):
        if self._just_evaluated:
            self._current = ""
            self._just_evaluated = False

        if ch == ".":
            if "." in self._current:
                return
            if self._current == "":
                self._current = "0."
            else:
                self._current += "."
        else:
            self._current += ch

        self._update_display(self._current)

    def _on_operator(self, op: str):
        if self._op is not None and self._current != "":
            if not self._compute():
                return

        if self._current != "":
            try:
                self._stored = float(self._current)
            except ValueError:
                self._show_warning("Некорректное число")
                return

        self._op = op
        self._current = ""
        self._just_evaluated = False
        if self._stored is not None:
            self._update_display(self._format(self._stored))

    def _on_equals(self):
        if self._op is None or self._stored is None or self._current == "":
            return
        if not self._compute():
            return
        self._op = None
        self._stored = None
        self._just_evaluated = True

    def _compute(self) -> bool:
        try:
            rhs = float(self._current)
        except ValueError:
            self._show_warning("Некорректное выражение")
            return False

        try:
            if self._op == "+":
                result = self._stored + rhs
            elif self._op == "-":
                result = self._stored - rhs
            elif self._op == "*":
                result = self._stored * rhs
            elif self._op == "/":
                if rhs == 0:
                    self._show_warning("Деление на ноль")
                    return False
                result = self._stored / rhs
            else:
                return False
        except Exception:
            self._show_warning("Ошибка вычисления")
            return False

        self._stored = result
        self._current = self._format(result)
        self._update_display(self._current)
        return True

    def _on_clear(self):
        self._current = ""
        self._stored = None
        self._op = None
        self._just_evaluated = False
        self._update_display("")

    def _on_backspace(self):
        if self._just_evaluated:
            self._current = ""
            self._just_evaluated = False
            self._update_display("")
            return
        self._current = self._current[:-1]
        self._update_display(self._current)

    def _on_about(self):
        QMessageBox.about(
            self,
            "О программе",
            "Калькулятор 6767676767676767676767"
        )

    @staticmethod
    def _format(value: float) -> str:
        if value == int(value):
            return str(int(value))
        return str(value)

    def _show_warning(self, text: str):
        QMessageBox.warning(self, "Ошибка", text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())