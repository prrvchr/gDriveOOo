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

import uno
import unohelper

from com.sun.star.logging import XLogger2  # @UnresolvedImport


class Logger(unohelper.Base,
             XLogger2):
    def __init__(self, ctx, logger, listeners, resolver=None):
        self._ctx = ctx
        self._logger = logger
        self._listeners = listeners
        self._resolver = resolver

    # XLogger
    @property
    def Name(self):
        return self._logger.Name

    @property
    def Level(self):
        return self._logger.Level

    @Level.setter
    def Level(self, value):
        self._logger.Level = value

    def addLogHandler(self, handler):
        self._logger.addLogHandler(handler)

    def removeLogHandler(self, handler):
        self._logger.removeLogHandler(handler)

    def isLoggable(self, level):
        return self._logger.isLoggable(level)

    def log(self, level, message):
        if self.isLoggable(level):
            self._log(level, message)

    def logp(self, level, clazz, method, message):
        if self.isLoggable(level):
            self._logp(level, clazz, method, message)

    # XLogger2
    @property
    def Logger(self):
        return self._logger

    @property
    def ResourceResolver(self):
        return self._resolver

    def hasEntryForId(self, resource):
        if self._resolver is None:
            return False
        return self._resolver.hasEntryForId(resource)

    def resolveString(self, resource, arguments):
        if self.hasEntryForId(resource):
            msg = self._resolver.resolveString(resource)
            if arguments:
                msg = msg.format(*arguments)
        else:
            msg = resource
        return msg

    def logrb(self, level, resource, arguments):
        if self.isLoggable(level):
            message = self.resolveString(resource, arguments)
            self._log(level, message)

    def logprb(self, level, clazz, method, resource, arguments):
        if self.isLoggable(level):
            message = self.resolveString(resource, arguments)
            self._logp(level, clazz, method, message)

    def addModifyListener(self, listener):
        self._listeners.add(listener)

    def removeModifyListener(self, listener):
        self._listeners.discard(listener)

    def _log(self, level, message):
        self._logger.log(level, message)
        self._notifyListener()

    def _logp(self, level, clazz, method, message):
        self._logger.logp(level, clazz, method, message)
        self._notifyListener()

    def _notifyListener(self):
        if self._listeners:
            event = uno.createUnoStruct('com.sun.star.lang.EventObject', self)
            for listener in list(self._listeners):
                listener.modified(event)
