import calculator
import sys
from PySide6.QtWidgets import QMainWindow, QApplication, QMessageBox
from PySide6.QtCore import Slot

class Calculator(QMainWindow, calculator.Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.first_number = None
        self.operation = None
        self.last_operation = None
        self.last_number = None
        self.new_input = True

        self.buttonsNum = [self.btn0, self.btn1, 
                           self.btn2, self.btn3, 
                           self.btn4, self.btn5, 
                           self.btn6, self.btn7, 
                           self.btn8, self.btn9]

        self.buttonsOperations = [self.btnPlus, self.btnMinus, self.btnMultiply, self.btnDivide]

        for button in self.buttonsNum:
            button.clicked.connect(self.add_digit)

        for button in self.buttonsOperations:
            button.clicked.connect(self.choose_operation)

        self.btnDot.clicked.connect(self.add_dot)
        
        self.btnClear.clicked.connect(self.clear_display)
        self.btnAway.clicked.connect(self.delete_last)

        self.btnEqual.clicked.connect(self.calculate)

    @Slot()
    def calculate(self):
        if not self.label.text():
            return
        if self.operation is None and self.last_operation is not None:
            self.operation = self.last_operation
            self.first_number = float(self.label.text())
            second_number = self.last_number
        else:
            second_number = float(self.label.text())

        if self.operation == "+":
            result = self.first_number + second_number
        elif self.operation == "-":
            result = self.first_number - second_number
        elif self.operation == "÷":
            if second_number == 0:
                QMessageBox.warning(self, "Ошибка", "Деление на ноль")
                return
            result = self.first_number / second_number
        elif self.operation == "×":
            result = self.first_number * second_number

        self.last_operation = self.operation
        self.last_number = second_number
                
        self.label.setText(str(result))

        self.new_input = True
        self.first_number = None
        self.operation = None

    @Slot()
    def choose_operation(self):
        if self.label.text():
            self.first_number = float(self.label.text())
            self.operation = self.sender().text()
            self.label.setText("")
            self.new_input = True 
        else:
            self.operation = self.sender().text()

    @Slot()
    def delete_last(self):
        self.label.setText(self.label.text()[:-1])
        if not self.label.text():
            self.new_input = True
        else:
            self.new_input = False

    @Slot()
    def clear_display(self):
        self.label.setText("")
        self.first_number = None
        self.operation = None
        self.new_input = True
        self.last_number = None
        self.last_operation = None

    @Slot()
    def add_dot(self):
        if "." not in self.label.text():
            if self.new_input:
                self.label.setText("0.")
                self.new_input = False
            else:
                self.label.setText(self.label.text() + ".")

    @Slot()
    def add_digit(self):
        if self.new_input:
            self.label.setText(self.sender().text())
        else:
            self.label.setText(self.label.text() + self.sender().text())

        self.new_input = False

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = Calculator()
    window.show()

    sys.exit(app.exec())