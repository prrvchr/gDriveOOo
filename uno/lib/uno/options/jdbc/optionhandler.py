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

import traceback


class OptionHandler(unohelper.Base,
                    XContainerWindowEventHandler):
    def __init__(self, manager):
        self._manager = manager

    # XContainerWindowEventHandler
    def callHandlerMethod(self, _window, event, method):
        try:
            handled = False
            if method == 'Level0':
                self._manager.setApiLevel(0)
                handled = True
            elif method == 'Level1':
                self._manager.setApiLevel(1)
                handled = True
            elif method == 'Level2':
                self._manager.setApiLevel(2)
                handled = True
            elif method == 'RowSet0':
                self._manager.setResultSetType(0)
                handled = True
            elif method == 'RowSet1':
                self._manager.setResultSetType(1)
                handled = True
            elif method == 'RowSet2':
                self._manager.setResultSetType(2)
                handled = True
            elif method == 'UseCache':
                self._manager.setCachedRowSet(event.Source.State)
                handled = True
            elif method == 'SystemTable':
                self._manager.setSystemTable(event.Source.State)
                handled = True
            return handled
        except Exception:
            print("WindowHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('Level0',
                'Level1',
                'Level2',
                'RowSet0',
                'RowSet1',
                'RowSet2',
                "UseCache",
                'SystemTable')
