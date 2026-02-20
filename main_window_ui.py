# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSlider, QSpacerItem, QStackedWidget,
    QStatusBar, QVBoxLayout, QWidget)
import background_image_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(827, 698)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(231, 255, 144, 220), stop:0.243094 rgba(160, 255, 241, 255), stop:0.486188 rgba(231, 212, 255, 255), stop:0.707182 rgba(255, 221, 210, 255), stop:1 rgba(202, 255, 206, 255));")
        self.verticalLayout_2 = QVBoxLayout(self.page)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_orig_img = QLabel(self.page)
        self.label_orig_img.setObjectName(u"label_orig_img")
        self.label_orig_img.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout.addWidget(self.label_orig_img)

        self.label_det_img = QLabel(self.page)
        self.label_det_img.setObjectName(u"label_det_img")
        self.label_det_img.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout.addWidget(self.label_det_img)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.pushButton_image = QPushButton(self.page)
        self.pushButton_image.setObjectName(u"pushButton_image")
        self.pushButton_image.setStyleSheet(u"background-color: rgb(193, 188, 188);")

        self.verticalLayout_2.addWidget(self.pushButton_image)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.page_2.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(231, 255, 144, 255), stop:0.243094 rgba(160, 255, 241, 255), stop:0.486188 rgba(231, 212, 255, 255), stop:0.707182 rgba(255, 221, 210, 255), stop:1 rgba(202, 255, 206, 255));")
        self.verticalLayout_3 = QVBoxLayout(self.page_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_orig_cap = QLabel(self.page_2)
        self.label_orig_cap.setObjectName(u"label_orig_cap")
        self.label_orig_cap.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_4.addWidget(self.label_orig_cap)

        self.label_det_cap = QLabel(self.page_2)
        self.label_det_cap.setObjectName(u"label_det_cap")
        self.label_det_cap.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_4.addWidget(self.label_det_cap)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)

        self.pushButton_cap = QPushButton(self.page_2)
        self.pushButton_cap.setObjectName(u"pushButton_cap")
        self.pushButton_cap.setStyleSheet(u"background-color: rgb(193, 188, 188);")

        self.verticalLayout_3.addWidget(self.pushButton_cap)

        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.page_3.setStyleSheet(u"background-color: rgb(217, 255, 237);")
        self.verticalLayout_4 = QVBoxLayout(self.page_3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_orig_video = QLabel(self.page_3)
        self.label_orig_video.setObjectName(u"label_orig_video")
        self.label_orig_video.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.label_orig_video)

        self.label_det_video = QLabel(self.page_3)
        self.label_det_video.setObjectName(u"label_det_video")
        self.label_det_video.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.label_det_video)


        self.verticalLayout_4.addLayout(self.horizontalLayout_5)

        self.horizontalSlider_progress = QSlider(self.page_3)
        self.horizontalSlider_progress.setObjectName(u"horizontalSlider_progress")
        self.horizontalSlider_progress.setOrientation(Qt.Orientation.Horizontal)

        self.verticalLayout_4.addWidget(self.horizontalSlider_progress)

        self.pushButton_pause = QPushButton(self.page_3)
        self.pushButton_pause.setObjectName(u"pushButton_pause")

        self.verticalLayout_4.addWidget(self.pushButton_pause)

        self.pushButton_video = QPushButton(self.page_3)
        self.pushButton_video.setObjectName(u"pushButton_video")
        self.pushButton_video.setStyleSheet(u"background-color: rgb(193, 188, 188);")

        self.verticalLayout_4.addWidget(self.pushButton_video)

        self.stackedWidget.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.page_4.setStyleSheet(u"background-image: url(:/2/QQ\u56fe\u724720230517183107.jpg) stretch;\n"
"\n"
"\n"
"\n"
"\n"
"           ")
        self.verticalLayout_5 = QVBoxLayout(self.page_4)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_6)

        self.label = QLabel(self.page_4)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"background-color: rgb(255, 251, 254);")

        self.horizontalLayout_3.addWidget(self.label)

        self.lineEdit_ip = QLineEdit(self.page_4)
        self.lineEdit_ip.setObjectName(u"lineEdit_ip")
        self.lineEdit_ip.setStyleSheet(u"background-color: rgb(255, 251, 254);")

        self.horizontalLayout_3.addWidget(self.lineEdit_ip)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)


        self.verticalLayout_5.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_5)

        self.label_2 = QLabel(self.page_4)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"background-color: rgb(255, 251, 254);")

        self.horizontalLayout_6.addWidget(self.label_2)

        self.lineEdit_port = QLineEdit(self.page_4)
        self.lineEdit_port.setObjectName(u"lineEdit_port")

        self.horizontalLayout_6.addWidget(self.lineEdit_port)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_2)


        self.verticalLayout_5.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_4)

        self.pushButton_link = QPushButton(self.page_4)
        self.pushButton_link.setObjectName(u"pushButton_link")

        self.horizontalLayout_7.addWidget(self.pushButton_link)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_3)


        self.verticalLayout_5.addLayout(self.horizontalLayout_7)

        self.stackedWidget.addWidget(self.page_4)

        self.verticalLayout.addWidget(self.stackedWidget)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSlider = QSlider(self.centralwidget)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_2.addWidget(self.horizontalSlider)

        self.label_conf_value = QLabel(self.centralwidget)
        self.label_conf_value.setObjectName(u"label_conf_value")

        self.horizontalLayout_2.addWidget(self.label_conf_value)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.comboBox_model = QComboBox(self.centralwidget)
        self.comboBox_model.setObjectName(u"comboBox_model")

        self.verticalLayout.addWidget(self.comboBox_model)

        self.comboBox_page = QComboBox(self.centralwidget)
        self.comboBox_page.setObjectName(u"comboBox_page")

        self.verticalLayout.addWidget(self.comboBox_page)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 827, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_orig_img.setText("")
        self.label_det_img.setText("")
        self.pushButton_image.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u9009\u62e9", None))
        self.label_orig_cap.setText("")
        self.label_det_cap.setText("")
        self.pushButton_cap.setText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u6444\u50cf\u5934", None))
        self.label_orig_video.setText("")
        self.label_det_video.setText("")
        self.pushButton_pause.setText(QCoreApplication.translate("MainWindow", u"\u6682\u505c", None))
        self.pushButton_video.setText(QCoreApplication.translate("MainWindow", u"\u89c6\u9891\u9009\u62e9", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"IP:", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Port:", None))
        self.pushButton_link.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5\u670d\u52a1\u5668", None))
        self.label_conf_value.setText(QCoreApplication.translate("MainWindow", u"\u7f6e\u4fe1\u5ea6\u9608\u503c\uff1a0.25", None))
    # retranslateUi

