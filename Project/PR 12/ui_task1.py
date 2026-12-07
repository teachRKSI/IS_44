# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'task1.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(360, 100)
        self.horizontalLayout = QHBoxLayout(Form)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnStart = QPushButton(Form)
        self.btnStart.setObjectName(u"btnStart")
        self.btnStart.setStyleSheet(u"background-color: #4caf50; color: white; padding: 8px;")

        self.horizontalLayout.addWidget(self.btnStart)

        self.btnPause = QPushButton(Form)
        self.btnPause.setObjectName(u"btnPause")
        self.btnPause.setStyleSheet(u"background-color: #ff9800; color: white; padding: 8px;")

        self.horizontalLayout.addWidget(self.btnPause)

        self.btnStop = QPushButton(Form)
        self.btnStop.setObjectName(u"btnStop")
        self.btnStop.setStyleSheet(u"background-color: #f44336; color: white; padding: 8px;")

        self.horizontalLayout.addWidget(self.btnStop)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u0423\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.btnStart.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u0430\u0440\u0442", None))
        self.btnPause.setText(QCoreApplication.translate("Form", u"\u041f\u0430\u0443\u0437\u0430", None))
        self.btnStop.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u043e\u043f", None))
    # retranslateUi

