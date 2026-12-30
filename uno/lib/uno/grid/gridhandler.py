#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-26 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   This Source Code Form is subject to the terms of the Mozilla Public              ║
║   License, v. 2.0. If a copy of the MPL was not distributed with this              ║
║   file, You can obtain one at https://mozilla.org/MPL/2.0/.                        ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

import unohelper

from com.sun.star.awt import XContainerWindowEventHandler
from com.sun.star.awt.grid import XGridDataListener
from com.sun.star.awt.grid import XGridSelectionListener

import traceback


class WindowHandler(unohelper.Base,
                    XContainerWindowEventHandler):
    def __init__(self, manager):
        self._manager = manager

# XContainerWindowEventHandler
    def callHandlerMethod(self, _window, event, method):
        try:
            handled = False
            if method == 'ShowColumns':
                self._manager.showColumns(event.Source.Model.State)
                handled = True
            elif method == 'SetColumn':
                self._manager.setColumn(event.Source.getSelectedItemPos())
                handled = True
            return handled
        except Exception:
            print("WindowHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('ShowColumns',
                'SetColumn')


class GridDataListener(unohelper.Base,
                       XGridDataListener):
    def __init__(self, manager):
        self._manager = manager

    # XGridDataListener
    def rowsInserted(self, _event):
        try:
            self._manager.dataGridChanged()
        except Exception:
            print("GridDataListener.rowsInserted() ERROR: %s" % traceback.format_exc())

    def rowsRemoved(self, _event):
        try:
            self._manager.dataGridChanged()
        except Exception:
            print("GridDataListener.rowsRemoved() ERROR: %s" % traceback.format_exc())

    def dataChanged(self, event):
        pass

    def rowHeadingChanged(self, event):
        pass

    def disposing(self, event):
        pass


class GridSelectionListener(unohelper.Base,
                            XGridSelectionListener):
    def __init__(self, manager, grid=1):
        self._manager = manager
        self._grid = grid

    # XGridSelectionListener
    def selectionChanged(self, event):
        try:
            control = event.Source
            index = control.getSelectedRows()[-1] if control.hasSelectedRows() else -1
            self._manager.changeGridSelection(index, self._grid)
        except Exception:
            print("GridSelectionListener.selectionChanged() ERROR: %s" % traceback.format_exc())

    def disposing(self, event):
        pass
