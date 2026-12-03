# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'calculator.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(801, 604)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 781, 581))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(16777215, 150))

        self.verticalLayout.addWidget(self.label)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.btn0 = QPushButton(self.verticalLayoutWidget)
        self.btn0.setObjectName(u"btn0")
        self.btn0.setMinimumSize(QSize(70, 70))
        self.btn0.setMaximumSize(QSize(70, 16777215))
        font = QFont()
        font.setFamilies([u"Trebuchet MS"])
        font.setPointSize(20)
        font.setBold(False)
        self.btn0.setFont(font)

        self.gridLayout_2.addWidget(self.btn0, 4, 1, 1, 1)

        self.btn1 = QPushButton(self.verticalLayoutWidget)
        self.btn1.setObjectName(u"btn1")
        self.btn1.setMinimumSize(QSize(70, 70))
        self.btn1.setMaximumSize(QSize(70, 16777215))
        self.btn1.setFont(font)

        self.gridLayout_2.addWidget(self.btn1, 1, 0, 1, 1)

        self.btn5 = QPushButton(self.verticalLayoutWidget)
        self.btn5.setObjectName(u"btn5")
        self.btn5.setMinimumSize(QSize(70, 70))
        self.btn5.setMaximumSize(QSize(70, 16777215))
        self.btn5.setFont(font)

        self.gridLayout_2.addWidget(self.btn5, 2, 1, 1, 1)

        self.btnPlus = QPushButton(self.verticalLayoutWidget)
        self.btnPlus.setObjectName(u"btnPlus")
        self.btnPlus.setMinimumSize(QSize(70, 70))
        self.btnPlus.setMaximumSize(QSize(70, 70))
        self.btnPlus.setFont(font)
        self.btnPlus.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnPlus, 0, 0, 1, 1)

        self.btn2 = QPushButton(self.verticalLayoutWidget)
        self.btn2.setObjectName(u"btn2")
        self.btn2.setMinimumSize(QSize(70, 70))
        self.btn2.setMaximumSize(QSize(70, 16777215))
        self.btn2.setFont(font)

        self.gridLayout_2.addWidget(self.btn2, 1, 1, 1, 1)

        self.btn7 = QPushButton(self.verticalLayoutWidget)
        self.btn7.setObjectName(u"btn7")
        self.btn7.setMinimumSize(QSize(70, 70))
        self.btn7.setMaximumSize(QSize(70, 16777215))
        self.btn7.setFont(font)

        self.gridLayout_2.addWidget(self.btn7, 3, 0, 1, 1)

        self.btnDot = QPushButton(self.verticalLayoutWidget)
        self.btnDot.setObjectName(u"btnDot")
        self.btnDot.setMinimumSize(QSize(70, 70))
        self.btnDot.setMaximumSize(QSize(70, 70))
        self.btnDot.setFont(font)
        self.btnDot.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnDot, 4, 0, 1, 1)

        self.btn9 = QPushButton(self.verticalLayoutWidget)
        self.btn9.setObjectName(u"btn9")
        self.btn9.setMinimumSize(QSize(70, 70))
        self.btn9.setMaximumSize(QSize(70, 16777215))
        self.btn9.setFont(font)

        self.gridLayout_2.addWidget(self.btn9, 3, 2, 1, 1)

        self.btnMultiply = QPushButton(self.verticalLayoutWidget)
        self.btnMultiply.setObjectName(u"btnMultiply")
        self.btnMultiply.setMinimumSize(QSize(70, 70))
        self.btnMultiply.setMaximumSize(QSize(70, 70))
        self.btnMultiply.setFont(font)
        self.btnMultiply.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnMultiply, 0, 2, 1, 1)

        self.btn6 = QPushButton(self.verticalLayoutWidget)
        self.btn6.setObjectName(u"btn6")
        self.btn6.setMinimumSize(QSize(70, 70))
        self.btn6.setMaximumSize(QSize(70, 16777215))
        self.btn6.setFont(font)

        self.gridLayout_2.addWidget(self.btn6, 2, 2, 1, 1)

        self.btnMinus = QPushButton(self.verticalLayoutWidget)
        self.btnMinus.setObjectName(u"btnMinus")
        self.btnMinus.setMinimumSize(QSize(70, 70))
        self.btnMinus.setMaximumSize(QSize(70, 70))
        self.btnMinus.setFont(font)
        self.btnMinus.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnMinus, 0, 1, 1, 1)

        self.btn3 = QPushButton(self.verticalLayoutWidget)
        self.btn3.setObjectName(u"btn3")
        self.btn3.setMinimumSize(QSize(70, 70))
        self.btn3.setMaximumSize(QSize(70, 16777215))
        self.btn3.setFont(font)

        self.gridLayout_2.addWidget(self.btn3, 1, 2, 1, 1)

        self.btn4 = QPushButton(self.verticalLayoutWidget)
        self.btn4.setObjectName(u"btn4")
        self.btn4.setMinimumSize(QSize(70, 70))
        self.btn4.setMaximumSize(QSize(70, 16777215))
        self.btn4.setFont(font)

        self.gridLayout_2.addWidget(self.btn4, 2, 0, 1, 1)

        self.btn8 = QPushButton(self.verticalLayoutWidget)
        self.btn8.setObjectName(u"btn8")
        self.btn8.setMinimumSize(QSize(70, 70))
        self.btn8.setMaximumSize(QSize(70, 16777215))
        self.btn8.setFont(font)

        self.gridLayout_2.addWidget(self.btn8, 3, 1, 1, 1)

        self.btnClear = QPushButton(self.verticalLayoutWidget)
        self.btnClear.setObjectName(u"btnClear")
        self.btnClear.setMinimumSize(QSize(70, 70))
        self.btnClear.setMaximumSize(QSize(70, 70))
        self.btnClear.setFont(font)
        self.btnClear.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnClear, 1, 3, 1, 1)

        self.btnAway = QPushButton(self.verticalLayoutWidget)
        self.btnAway.setObjectName(u"btnAway")
        self.btnAway.setMinimumSize(QSize(70, 70))
        self.btnAway.setMaximumSize(QSize(70, 70))
        self.btnAway.setFont(font)
        self.btnAway.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnAway, 2, 3, 1, 1)

        self.btnDivide = QPushButton(self.verticalLayoutWidget)
        self.btnDivide.setObjectName(u"btnDivide")
        self.btnDivide.setMinimumSize(QSize(70, 70))
        self.btnDivide.setMaximumSize(QSize(70, 70))
        self.btnDivide.setFont(font)
        self.btnDivide.setStyleSheet(u"background-color: rgb(243, 243, 243);")

        self.gridLayout_2.addWidget(self.btnDivide, 0, 3, 1, 1)

        self.btnEqual = QPushButton(self.verticalLayoutWidget)
        self.btnEqual.setObjectName(u"btnEqual")
        self.btnEqual.setMaximumSize(QSize(16777215, 70))
        self.btnEqual.setFont(font)
        self.btnEqual.setStyleSheet(u"background-color: rgb(255, 170, 0);")

        self.gridLayout_2.addWidget(self.btnEqual, 4, 2, 1, 2)


        self.gridLayout.addLayout(self.gridLayout_2, 0, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"", None))
        self.btn0.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.btn1.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.btn5.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.btnPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.btn2.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.btn7.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.btnDot.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.btn9.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.btnMultiply.setText(QCoreApplication.translate("MainWindow", u"\u00d7", None))
        self.btn6.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.btnMinus.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.btn3.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.btn4.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.btn8.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.btnClear.setText(QCoreApplication.translate("MainWindow", u"C", None))
        self.btnAway.setText(QCoreApplication.translate("MainWindow", u"\u2190", None))
        self.btnDivide.setText(QCoreApplication.translate("MainWindow", u"\u00f7", None))
        self.btnEqual.setText(QCoreApplication.translate("MainWindow", u"=", None))
    # retranslateUi

