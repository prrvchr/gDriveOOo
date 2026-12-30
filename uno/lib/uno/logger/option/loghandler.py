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


class LogHandler(unohelper.Base,
                 XContainerWindowEventHandler):
    def __init__(self, manager):
        self._manager = manager

    # XContainerWindowEventHandler
    def callHandlerMethod(self, _dialog, event, method):
        try:
            handled = False
            if method == 'SetLogger':
                self._manager.setLogger(event.Source.getSelectedItem())
                handled = True
            elif method == 'EnableLogger':
                self._manager.enableLogger(bool(event.Source.State))
                handled = True
            elif method == 'ConsoleHandler':
                self._manager.toggleHandler(0)
                handled = True
            elif method == 'FileHandler':
                self._manager.toggleHandler(1)
                handled = True
            elif method == 'ToggleRoller':
                self._manager.toggleRoller(event.Source.State)
                handled = True
            elif method == 'ViewLog':
                self._manager.viewLog()
                handled = True
            elif method == 'SetLevel':
                self._manager.setLevel(event.Source.getSelectedItemPos())
                handled = True
            return handled
        except Exception:
            print("LogHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('SetLogger',
                'EnableLogger',
                'ConsoleHandler',
                'FileHandler',
                'ToggleRoller',
                'ViewLog',
                'SetLevel')
