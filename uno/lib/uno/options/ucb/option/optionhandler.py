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
            if method == 'EnableShare':
                self._manager.enableShare(bool(event.Source.State))
                handled = True
            elif method == 'EnableSync':
                self._manager.enableSync(True)
                handled = True
            elif method == 'DisableSync':
                self._manager.enableSync(False)
                handled = True
            elif method == 'Reset':
                self._manager.setReset(bool(event.Source.State))
                handled = True
            elif method == 'ViewData':
                self._manager.viewData()
                handled = True
            elif method == 'ViewFile':
                self._manager.viewFile()
                handled = True
            elif method == 'Download':
                self._manager.download()
                handled = True
            elif method == 'Upload':
                self._manager.upload()
                handled = True
            elif method == 'SpinUp1':
                self._manager.spinUp(0)
                handled = True
            elif method == 'SpinDown1':
                self._manager.spinDown(0)
                handled = True
            elif method == 'SpinUp2':
                self._manager.spinUp(1)
                handled = True
            elif method == 'SpinDown2':
                self._manager.spinDown(1)
                handled = True
            elif method == 'EnableMacro':
                self._manager.enableMacro(bool(event.Source.State))
                handled = True
            elif method == 'Customize':
                self._manager.customizeMenu()
                handled = True
            return handled
        except Exception:
            print("OptionHandler.callHandlerMethod() ERROR: %s" % traceback.format_exc())

    def getSupportedMethodNames(self):
        return ('EnableShare',
                'EnableSync',
                'DisableSync',
                'Reset',
                'ViewData',
                'ViewFile',
                'Download',
                'Upload',
                'SpinUp1',
                'SpinDown1',
                'SpinUp2',
                'SpinDown2',
                'EnableMacro',
                'Customize')
