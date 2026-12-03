# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'first_part.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 300)
        self.horizontalLayoutWidget = QWidget(Form)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 10, 381, 271))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnStart = QPushButton(self.horizontalLayoutWidget)
        self.btnStart.setObjectName(u"btnStart")
        self.btnStart.setEnabled(True)
        self.btnStart.setMinimumSize(QSize(0, 50))
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        font.setItalic(False)
        self.btnStart.setFont(font)
        self.btnStart.setStyleSheet(u"background-color: rgb(85, 170, 127);")

        self.horizontalLayout.addWidget(self.btnStart)

        self.btnPause = QPushButton(self.horizontalLayoutWidget)
        self.btnPause.setObjectName(u"btnPause")
        self.btnPause.setMinimumSize(QSize(0, 50))
        font1 = QFont()
        font1.setPointSize(18)
        font1.setBold(True)
        self.btnPause.setFont(font1)
        self.btnPause.setStyleSheet(u"background-color: rgb(0, 170, 255);")

        self.horizontalLayout.addWidget(self.btnPause)

        self.btnStop = QPushButton(self.horizontalLayoutWidget)
        self.btnStop.setObjectName(u"btnStop")
        self.btnStop.setMinimumSize(QSize(0, 50))
        self.btnStop.setFont(font1)
        self.btnStop.setStyleSheet(u"background-color: rgb(170, 85, 0);")

        self.horizontalLayout.addWidget(self.btnStop)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.btnStart.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u0430\u0440\u0442", None))
        self.btnPause.setText(QCoreApplication.translate("Form", u"\u041f\u0430\u0443\u0437\u0430", None))
        self.btnStop.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u043e\u043f", None))
    # retranslateUi

