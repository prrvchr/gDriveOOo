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
from com.sun.star.awt import XItemListener

from com.sun.star.util import XCloseListener

import traceback


class WindowHandler(unohelper.Base,
                    XContainerWindowEventHandler):
    def __init__(self, manager):
        self._manager = manager

# XContainerWindowEventHandler
    def callHandlerMethod(self, _dialog, _event, method):
        try:
            handled = False
            if method == 'Help':
                handled = True
            elif method == 'Previous':
                self._manager.travelPrevious()
                handled = True
            elif method == 'Next':
                self._manager.travelNext()
                handled = True
            elif method == 'Finish':
                self._manager.doFinish()
                handled = True
            elif method == 'Cancel':
                self._manager.doCancel()
                handled = True
            return handled
        except Exception:
            print("WindowHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('Help',
                'Previous',
                'Next',
                'Finish',
                'Cancel')


class ItemListener(unohelper.Base,
                   XItemListener):
    def __init__(self, manager):
        self._manager = manager

# XItemListener
    def itemStateChanged(self, event):
        try:
            if self._manager:
                self._manager.changeRoadmapStep(event.ItemId)
        except Exception:
            print("ItemListener.itemStateChanged() ERROR: %s" % traceback.format_exc())

    def disposing(self, _event):
        self._manager = None


class CloseListener(unohelper.Base,
                    XCloseListener):
    def __init__(self, manager):
        self._manager = manager

    # XCloseListener
    def queryClosing(self, event, ownership):
        if self._manager:
            self._manager.queryClosing(event.Source, ownership)

    def notifyClosing(self, event):
        if self._manager:
            self._manager.notifyClosing(event.Source)

    def disposing(self, _event):
        self._manager = None
