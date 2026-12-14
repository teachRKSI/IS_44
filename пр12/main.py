import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui_calculator import Ui_MainWindow


class CalculatorWindow(QMainWindow, Ui_MainWindow):
    def init(self):
        super().init()
        self.setupUi(self)

        self.first_operand = None
        self.pending_op = None
        self.last_operand = None
        self.last_op = None
        self.waiting_for_operand = False

        digit_buttons = [
            self.btn0, self.btn1, self.btn2, self.btn3, self.btn4,
            self.btn5, self.btn6, self.btn7, self.btn8, self.btn9,
        ]
        for btn in digit_buttons:
            btn.clicked.connect(self.on_digit_clicked)

        self.btnDot.clicked.connect(self.on_dot_clicked)
        self.btnClear.clicked.connect(self.on_clear_clicked)
        self.btnBackspace.clicked.connect(self.on_backspace_clicked)

        for btn in (self.btnAdd, self.btnSub, self.btnMul, self.btnDiv):
            btn.clicked.connect(self.on_operator_clicked)

        self.btnEq.clicked.connect(self.on_equals_clicked)
        self.actionAbout.triggered.connect(self.on_about)

    @staticmethod
    def _format_number(value: float) -> str:
        if value.is_integer():
            return str(int(value))
        return f"{value:.10g}"

    def _calculate(self, left: float, right: float, op: str) -> float:
        if op == "+":
            return left + right
        if op == "−":
            return left - right
        if op == "×":
            return left * right
        if op == "÷":
            if right == 0:
                raise ZeroDivisionError("Деление на ноль невозможно.")
            return left / right
        raise ValueError("Неизвестная операция.")

    @Slot()
    def on_digit_clicked(self):
        digit = self.sender().text()
        if self.waiting_for_operand:
            self.display.setText(digit)
            self.waiting_for_operand = False
        else:
            current = self.display.text()
            if current == "0":
                self.display.setText(digit)
            else:
                self.display.setText(current + digit)

    @Slot()
    def on_dot_clicked(self):
        if self.waiting_for_operand:
            self.display.setText("0.")
            self.waiting_for_operand = False
            return

        current = self.display.text()
        if "." not in current:
            self.display.setText("0." if not current else current + ".")

    @Slot()
    def on_clear_clicked(self):
        self.display.clear()
        self.first_operand = None
        self.pending_op = None
        self.last_operand = None
        self.last_op = None
        self.waiting_for_operand = False

    @Slot()
    def on_backspace_clicked(self):
        if self.waiting_for_operand:
            return
        current = self.display.text()
        if current:
            self.display.setText(current[:-1])

    @Slot()
    def on_operator_clicked(self):
        op = self.sender().text()
        text = self.display.text()

        if not text:
            if self.first_operand is not None:
                self.pending_op = op
            return

        try:
            current_value = float(text)
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Некорректное число.")
            return

        if self.first_operand is not None and self.pending_op is not None and not self.waiting_for_operand:
            try:
                result = self._calculate(self.first_operand, current_value, self.pending_op)
            except ZeroDivisionError as exc:
                QMessageBox.warning(self, "Ошибка", str(exc))
                return
            self.first_operand = result
        else:
            self.first_operand = current_value

        self.pending_op = op
        self.last_operand = None
        self.last_op = None
        self.display.clear()
        self.waiting_for_operand = False

        @Slot()
        def on_equals_clicked(self):
            text = self.display.text()
            if not text:
                QMessageBox.warning(self, "Ошибка", "Некорректное выражение.")
                return

            try:
                current_value = float(text)
            except ValueError:
                QMessageBox.warning(self, "Ошибка", "Некорректное выражение.")
                return

            if self.pending_op is not None and self.first_operand is not None:
                try:
                    result = self._calculate(self.first_operand, current_value, self.pending_op)
                except ZeroDivisionError as exc:
                    QMessageBox.warning(self, "Ошибка", str(exc))
                    return

                self.last_operand = current_value
                self.last_op = self.pending_op
                self.first_operand = None
                self.pending_op = None
                self.display.setText(self._format_number(result))
                self.waiting_for_operand = True

            elif self.last_op is not None and self.last_operand is not None:
                try:
                    result = self._calculate(current_value, self.last_operand, self.last_op)
                except ZeroDivisionError as exc:
                    QMessageBox.warning(self, "Ошибка", str(exc))
                    return

                self.display.setText(self._format_number(result))
                self.waiting_for_operand = True

        @Slot()
        def on_about(self):
            QMessageBox.about(self, "О программе", "Калькулятор на PySide6\nПрактическое занятие №12")

    if name == "main":
        app = QApplication(sys.argv)
        window = CalculatorWindow()
        window.show()
        sys.exit(app.exec())