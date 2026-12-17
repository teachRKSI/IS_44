# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QPushButton, QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 300)
        self.btnStart = QPushButton(Form)
        self.btnStart.setObjectName(u"btnStart")
        self.btnStart.setGeometry(QRect(30, 90, 81, 26))
        self.btnStart.setStyleSheet(u"background: rgb(0, 255, 0)")
        self.btnStop = QPushButton(Form)
        self.btnStop.setObjectName(u"btnStop")
        self.btnStop.setGeometry(QRect(150, 90, 81, 26))
        self.btnStop.setStyleSheet(u"background: rgb(85, 0, 0)")
        self.btnPause = QPushButton(Form)
        self.btnPause.setObjectName(u"btnPause")
        self.btnPause.setGeometry(QRect(260, 90, 81, 26))
        self.btnPause.setStyleSheet(u"background: rgb(255, 170, 0)")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.btnStart.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u0430\u0440\u0442", None))
        self.btnStop.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u043e\u043f", None))
        self.btnPause.setText(QCoreApplication.translate("Form", u"\u041f\u0430\u0443\u0437\u0430", None))
    # retranslateUi

