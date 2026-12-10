# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'linz_schema_drop_tables_dialogfNNmkM.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QAbstractItemView, QAbstractScrollArea, QApplication, QDialog,
    QGridLayout, QLabel, QListView, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        Dialog.resize(400, 250)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        Dialog.setMinimumSize(QSize(400, 250))
        Dialog.setMaximumSize(QSize(600, 800))
        Dialog.setSizeGripEnabled(False)
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.tablesLabel = QLabel(Dialog)
        self.tablesLabel.setObjectName(u"tablesLabel")

        self.verticalLayout.addWidget(self.tablesLabel)

        self.tablesList = QListWidget(Dialog)
        self.tablesList.setObjectName(u"tablesList")
        sizePolicy.setHeightForWidth(self.tablesList.sizePolicy().hasHeightForWidth())
        self.tablesList.setSizePolicy(sizePolicy)
        self.tablesList.setMaximumSize(QSize(16777215, 16777215))
        self.tablesList.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"color: rgb(0, 0, 0);")
        self.tablesList.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)
        self.tablesList.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tablesList.setProperty(u"showDropIndicator", False)
        self.tablesList.setDefaultDropAction(Qt.DropAction.CopyAction)
        self.tablesList.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.tablesList.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tablesList.setIconSize(QSize(12, 12))
        self.tablesList.setResizeMode(QListView.ResizeMode.Adjust)
        self.tablesList.setViewMode(QListView.ViewMode.ListMode)

        self.verticalLayout.addWidget(self.tablesList)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setHorizontalSpacing(5)
        self.gridLayout.setVerticalSpacing(0)
        self.gridLayout.setContentsMargins(5, -1, 5, -1)
        self.cancelButton = QPushButton(Dialog)
        self.cancelButton.setObjectName(u"cancelButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.cancelButton.sizePolicy().hasHeightForWidth())
        self.cancelButton.setSizePolicy(sizePolicy1)
        self.cancelButton.setMinimumSize(QSize(0, 0))
        self.cancelButton.setMaximumSize(QSize(16777215, 16777215))
        self.cancelButton.setAutoDefault(False)

        self.gridLayout.addWidget(self.cancelButton, 1, 2, 1, 1)

        self.okButton = QPushButton(Dialog)
        self.okButton.setObjectName(u"okButton")
        sizePolicy1.setHeightForWidth(self.okButton.sizePolicy().hasHeightForWidth())
        self.okButton.setSizePolicy(sizePolicy1)
        self.okButton.setMinimumSize(QSize(0, 0))
        self.okButton.setMaximumSize(QSize(16777215, 16777215))
        self.okButton.setBaseSize(QSize(0, 34))
        self.okButton.setAutoDefault(False)
        self.okButton.setFlat(False)

        self.gridLayout.addWidget(self.okButton, 1, 1, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 1, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog)

        self.okButton.setDefault(True)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Drop GIS Tables", None))
        self.tablesLabel.setText(QCoreApplication.translate("Dialog", u"Tables:", None))
        self.cancelButton.setText(QCoreApplication.translate("Dialog", u"Cancel", None))
        self.okButton.setText(QCoreApplication.translate("Dialog", u"OK", None))
    # retranslateUi

