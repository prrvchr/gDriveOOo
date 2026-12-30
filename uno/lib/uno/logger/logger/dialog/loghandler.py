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

from com.sun.star.util import XCloseListener

import traceback


class LogHandler(unohelper.Base,
                 XContainerWindowEventHandler):
    def __init__(self, manager):
        self._manager = manager

    # XContainerWindowEventHandler
    def callHandlerMethod(self, _dialog, event, method):
        try:
            handled = False
            if method == 'LogInfos':
                self._manager.logInfos()
                handled = True
            elif method == 'ClearLog':
                self._manager.clearLog()
                handled = True
            elif method == 'ShowOptions':
                self._manager.showOptions(event.Source.Model.State)
                handled = True
            elif method == 'CloseLog':
                self._manager.closeLog()
                handled = True
            return handled
        except Exception:
            print("LogHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('LogInfos',
                'ClearLog',
                'ShowOptions',
                'CloseLog')


class CloseListener(unohelper.Base,
                    XCloseListener):
    def __init__(self, manager):
        self._manager = manager

    # XCloseListener
    def queryClosing(self, event, ownership):
        self._manager.queryClosing(event.Source, ownership)

    def notifyClosing(self, event):
        self._manager.notifyClosing(event.Source)

    def disposing(self, event):
        pass
