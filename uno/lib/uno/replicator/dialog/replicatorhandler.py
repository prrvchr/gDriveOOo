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

from ...logger.decorator import log_exception


class ReplicatorHandler(unohelper.Base,
                        XContainerWindowEventHandler):
    def __init__(self, ctx, manager):
        self._ctx = ctx
        self._manager = manager

    # XContainerWindowEventHandler
    @log_exception(50101, basename='Replicator', default=False)
    def callHandlerMethod(self, _dialog, _event, method):
        handled = False
        if method == 'ViewLog':
            self._manager.viewLog()
            handled = True
        elif method == 'CloseReplicator':
            self._manager.closeReplicator()
            handled = True
        return handled

    def getSupportedMethodNames(self):
        return ('ViewLog',
                'CloseReplicator')


class ReplicatorListener(unohelper.Base,
                         XCloseListener):
    def __init__(self, ctx, manager):
        self._ctx = ctx
        self._manager = manager

    # XCloseListener
    @log_exception(60101, basename='Replicator')
    def queryClosing(self, event, ownership):
        self._manager.queryClosing(event.Source, ownership)

    @log_exception(60201, basename='Replicator')
    def notifyClosing(self, event):
        self._manager.notifyClosing(event.Source)

    def disposing(self, _event):
        self._manager = None
