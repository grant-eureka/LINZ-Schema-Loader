# -*- coding: utf-8 -*-
# Created on : Apr 14, 2025, 6:39:30 PM
# Author     : Grant
# Creates the schema selection dialog

import importlib.util
if importlib.util.find_spec("PyQt"):
    from PyQt import Qt, QDialog, QListWidgetItem
    from ui_linz_schema_drop_tables_dialog import Ui_Dialog
    from linz_schema_utilities import MessageBoxes
    from linz_schema_utilities import Utilities
else:
    from .PyQt import Qt, QDialog, QListWidgetItem
    from .ui_linz_schema_drop_tables_dialog import Ui_Dialog
    from .linz_schema_utilities import MessageBoxes
    from .linz_schema_utilities import Utilities


class SchemaDropTablesDialog(QDialog):
    def __init__(self, parent, grandparent, tables):
        """
        Constructor
        """
        super(SchemaDropTablesDialog, self).__init__(grandparent)
        #   Set up the user interface that is constructed with Qt Designer.
        self.setStyleSheet(Utilities.stylesheet())
        self.parent = parent
        self.grandparent = grandparent
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setWindowTitle(
            Utilities.getApptitle(grandparent) + ' - Schema Create')

        self.ui.tablesList.setToolTip(MessageBoxes.translate(
            grandparent, 'Select tables to drop'))
        for table in tables:
            item = QListWidgetItem(table[1])
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Unchecked)
            if table[0] == 'TABLE':
                item.setIcon(grandparent.databaseTableIcon)
            elif table[0] == 'VIEW':
                item.setIcon(grandparent.databaseViewIcon)
            elif table[0] == 'FEATURE TABLE':
                item.setIcon(grandparent.geometryTableIcon)
            elif table[0] == 'FEATURE VIEW':
                item.setIcon(grandparent.geometryViewIcon)
            else:
                item.setIcon(grandparent.databaseNullIcon)
            self.ui.tablesList.addItem(item)
        self.ui.tablesList.itemPressed.connect(self.tablesListClicked)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)

        self.ui.okButton.clicked.connect(self.ok)
        self.ui.cancelButton.clicked.connect(self.cancel)

        # set buttons same as QMessageBox standard buttons
        self.ui.okButton.setText(
            grandparent.standardOkButton.text().replace("&", ""))
        self.ui.okButton.setIcon(
            grandparent.standardOkButton.icon())
        self.ui.okButton.setIconSize(
            grandparent.standardOkButton.iconSize())
        self.ui.okButton.setFont(
            grandparent.standardOkButton.font())
        self.ui.cancelButton.setText(
            grandparent.standardCancelButton.text().replace("&", ""))
        self.ui.cancelButton.setIcon(
            grandparent.standardCancelButton.icon())
        self.ui.cancelButton.setIconSize(
            grandparent.standardCancelButton.iconSize())
        self.ui.cancelButton.setFont(
            grandparent.standardCancelButton.font())

    def tablesListClicked(self, item):
        self.ui.tablesList.blockSignals(True)
        if isinstance(item, QListWidgetItem):
            if item.checkState() == Qt.CheckState.Checked:
                item.setCheckState(Qt.CheckState.Unchecked)
            else:
                item.setCheckState(Qt.CheckState.Checked)
        self.ui.tablesList.blockSignals(False)

    def ok(self):
        selection = []
        for x in range(self.ui.tablesList.count()):
            item = self.ui.tablesList.item(x)
            if item.checkState() == Qt.CheckState.Checked:
                icon = item.icon().cacheKey()
                if icon == self.grandparent.databaseTableIcon.cacheKey():
                    type = 'TABLE'
                elif icon == self.grandparent.databaseViewIcon.cacheKey():
                    type = 'VIEW'
                elif icon == self.grandparent.geometryTableIcon.cacheKey():
                    type = 'FEATURE TABLE'
                elif icon == self.grandparent.geometryViewIcon.cacheKey():
                    type = 'FEATURE VIEW'
                else:
                    type = None
                selection.append(tuple([type, item.text()]))
        self.parent.setGISTables(selection)
        self.accept()

    def cancel(self):
        self.parent.setGISTables(None)
        self.reject()

    def closeWindow(self):
        self.close()

    # Cleanup before attribute table window closes
    def cleanupWhenWindowClosed(self):
        self.ui.okButton.clicked.disconnect(self.ok)
        self.ui.cancelButton.clicked.disconnect(self.cancel)

    # Trigger action for when close event occurs
    def closeEvent(self, event):
        self.cleanupWhenWindowClosed()
