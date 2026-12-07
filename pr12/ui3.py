# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file '3.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(637, 669)
        self.actionAbout = QAction(MainWindow)
        self.actionAbout.setObjectName(u"actionAbout")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(9, 129, 621, 481))
        self.gridLayout_3 = QGridLayout(self.gridLayoutWidget)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.btn2 = QPushButton(self.gridLayoutWidget)
        self.btn2.setObjectName(u"btn2")
        font = QFont()
        font.setFamilies([u"Segoe UI Variable Small Semibold"])
        font.setPointSize(25)
        self.btn2.setFont(font)
        self.btn2.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn2, 3, 1, 1, 1)

        self.pushButton = QPushButton(self.gridLayoutWidget)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy)
        self.pushButton.setFont(font)
        self.pushButton.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.pushButton, 0, 0, 1, 1)

        self.btn9 = QPushButton(self.gridLayoutWidget)
        self.btn9.setObjectName(u"btn9")
        self.btn9.setFont(font)
        self.btn9.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn9, 1, 2, 1, 1)

        self.btn4 = QPushButton(self.gridLayoutWidget)
        self.btn4.setObjectName(u"btn4")
        self.btn4.setFont(font)
        self.btn4.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn4, 2, 0, 1, 1)

        self.btn = QPushButton(self.gridLayoutWidget)
        self.btn.setObjectName(u"btn")
        self.btn.setFont(font)
        self.btn.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn, 4, 0, 1, 1)

        self.btn8 = QPushButton(self.gridLayoutWidget)
        self.btn8.setObjectName(u"btn8")
        self.btn8.setFont(font)
        self.btn8.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn8, 1, 1, 1, 1)

        self.btnBack = QPushButton(self.gridLayoutWidget)
        self.btnBack.setObjectName(u"btnBack")
        self.btnBack.setFont(font)
        self.btnBack.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnBack, 0, 2, 1, 1)

        self.btn1 = QPushButton(self.gridLayoutWidget)
        self.btn1.setObjectName(u"btn1")
        self.btn1.setFont(font)
        self.btn1.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn1, 3, 0, 1, 1)

        self.btn3 = QPushButton(self.gridLayoutWidget)
        self.btn3.setObjectName(u"btn3")
        self.btn3.setFont(font)
        self.btn3.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn3, 3, 2, 1, 1)

        self.btnDot = QPushButton(self.gridLayoutWidget)
        self.btnDot.setObjectName(u"btnDot")
        self.btnDot.setFont(font)
        self.btnDot.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnDot, 4, 2, 1, 1)

        self.btn5 = QPushButton(self.gridLayoutWidget)
        self.btn5.setObjectName(u"btn5")
        self.btn5.setFont(font)
        self.btn5.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn5, 2, 1, 1, 1)

        self.btn7 = QPushButton(self.gridLayoutWidget)
        self.btn7.setObjectName(u"btn7")
        self.btn7.setFont(font)
        self.btn7.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn7, 1, 0, 1, 1)

        self.btnClear = QPushButton(self.gridLayoutWidget)
        self.btnClear.setObjectName(u"btnClear")
        self.btnClear.setFont(font)
        self.btnClear.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnClear, 0, 1, 1, 1)

        self.btn0 = QPushButton(self.gridLayoutWidget)
        self.btn0.setObjectName(u"btn0")
        self.btn0.setFont(font)
        self.btn0.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn0, 4, 1, 1, 1)

        self.btn6 = QPushButton(self.gridLayoutWidget)
        self.btn6.setObjectName(u"btn6")
        self.btn6.setFont(font)
        self.btn6.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btn6, 2, 2, 1, 1)

        self.btnDiv = QPushButton(self.gridLayoutWidget)
        self.btnDiv.setObjectName(u"btnDiv")
        self.btnDiv.setFont(font)
        self.btnDiv.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnDiv, 0, 3, 1, 1)

        self.btnMul = QPushButton(self.gridLayoutWidget)
        self.btnMul.setObjectName(u"btnMul")
        self.btnMul.setFont(font)
        self.btnMul.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnMul, 1, 3, 1, 1)

        self.btnMinus = QPushButton(self.gridLayoutWidget)
        self.btnMinus.setObjectName(u"btnMinus")
        self.btnMinus.setFont(font)
        self.btnMinus.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnMinus, 2, 3, 1, 1)

        self.btnPlus = QPushButton(self.gridLayoutWidget)
        self.btnPlus.setObjectName(u"btnPlus")
        self.btnPlus.setFont(font)
        self.btnPlus.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnPlus, 3, 3, 1, 1)

        self.btnEq = QPushButton(self.gridLayoutWidget)
        self.btnEq.setObjectName(u"btnEq")
        self.btnEq.setFont(font)
        self.btnEq.setStyleSheet(u"background:qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(255, 0, 0, 255), stop:0.166 rgba(255, 255, 0, 255), stop:0.333 rgba(0, 255, 0, 255), stop:0.5 rgba(0, 255, 255, 255), stop:0.666 rgba(0, 0, 255, 255), stop:0.833 rgba(255, 0, 255, 255), stop:1 rgba(255, 0, 0, 255));\n"
"color:rgb(0, 0, 0)")

        self.gridLayout_3.addWidget(self.btnEq, 4, 3, 1, 1)

        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 20, 621, 111))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.verticalLayoutWidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.display = QLineEdit(self.frame)
        self.display.setObjectName(u"display")
        self.display.setGeometry(QRect(2, 5, 611, 101))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI Variable Display Semibold"])
        font1.setPointSize(25)
        font1.setBold(True)
        self.display.setFont(font1)
        self.display.setReadOnly(True)

        self.verticalLayout_2.addWidget(self.frame)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 637, 33))
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuHelp.addAction(self.actionAbout)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAbout.setText(QCoreApplication.translate("MainWindow", u"About", None))
        self.btn2.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.pushButton.setText("")
        self.btn9.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.btn4.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.btn.setText("")
        self.btn8.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.btnBack.setText(QCoreApplication.translate("MainWindow", u"<-", None))
        self.btn1.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.btn3.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.btnDot.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.btn5.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.btn7.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.btnClear.setText(QCoreApplication.translate("MainWindow", u"C", None))
        self.btn0.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.btn6.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.btnDiv.setText(QCoreApplication.translate("MainWindow", u":", None))
        self.btnMul.setText(QCoreApplication.translate("MainWindow", u"x", None))
        self.btnMinus.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.btnPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.btnEq.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.display.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

