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

from .logmodel import LogModel

from .logview import LogView

from .loghandler import LogHandler

from ...logger.listener import LoggerListener

from ...logger.helper import showLogger

from contextlib import contextmanager


class LogManager():
    def __init__(self, ctx, window, restart, mode=0):
        self._ctx = ctx
        self._model = LogModel(ctx, LoggerListener(self.updateLoggers), restart, mode)
        self._view = LogView(ctx, window, LogHandler(self))
        self._update = True

    @contextmanager
    def _noUpdate(self):
        self._update = False
        try:
            yield
        finally:
            self._update = True

# LogManager getter methods
    def getLayout(self):
        return self._view.getLayout()

# LogManager setter methods
    def dispose(self):
        self._model.dispose()
        self._view.dispose()

    # LogManager setter methods called by OptionManager
    def init(self):
        with self._noUpdate():
            self._view.initView(self._model.initLoggers())
            self._view.setLogSetting(*self._model.getLoggerSetting(self._view.getLogger()))

    def setJavaLogger(self, mode):
        self._model.setJavaLogger(mode)
        self.updateLoggers()

    def saveSetting(self):
        return self._model.saveSetting()

    # LogManager setter methods called by LoggerListener
    def updateLoggers(self):
        name = self._view.getLogger()
        loggers = self._model.getLoggerNames()
        self._view.updateLoggers(loggers)
        if name in loggers:
            with self._noUpdate():
                self._view.setLogger(name)
        elif loggers:
            with self._noUpdate():
                self._view.setLogger(loggers[0])

    # LogManager setter methods called by WindowHandler
    def setLogger(self, name):
        with self._noUpdate():
            self._view.setLogSetting(*self._model.getLoggerSetting(name))

    def enableLogger(self, enabled):
        if self._update:
            self._view.enableLogger(enabled, self._model.enableLogger(self._view.getLogger(), enabled))

    def toggleHandler(self, index):
        enabled = bool(index)
        if self._update:
            self._model.toggleHandler(self._view.getLogger(), index, self._view.getRollerHandler())
        self._view.enableRoller(enabled)
        self._view.enableViewer(enabled)

    def toggleRoller(self, state):
        if self._update:
            self._model.toggleHandler(self._view.getLogger(), 1, state)

    def setLevel(self, level):
        if self._update:
            self._model.setLevel(self._view.getLogger(), level)

    def viewLog(self):
        name = self._view.getLogger()
        logger = self._model.getLogger(name)
        handler, url = self._model.getDynamicHandler(name)
        showLogger(self._ctx, Name=name, Logger=logger, Handler=handler, Url=url)
