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

from .loghandler import CloseListener

from .loghandler import LogHandler

from ..loghandler import ViewHandler

from ...unotool.jobmanager import JobManager

from ...config.restart import Restart

from ...unotool.helper import notifyDispatch


class LogManager(JobManager):
    def __init__(self, ctx, job, logger, handler=None, url=None, dispatch=None, **_kwargs):
        super().__init__(ctx)
        self._job = job
        self._disposed = False
        self._dispatch = dispatch
        self._custom = handler
        if handler:
            logger.addLogHandler(handler)
        self._model = LogModel(ctx, self.configChanged, logger, handler, url)
        self._listener = CloseListener(self)
        self._view = LogView(ctx, LogHandler(self), self._listener, *self._model.getInitData())
        self._handler = ViewHandler(ctx, self.publish)
        logger.addLogHandler(self._handler)
        self._handler.reset(self._model.getLoggerData())
        Restart.addObserver(self.onRestartChanged)

    def publish(self, text, reset):
        if self._disposed:
            return
        self._view.setLogger(text, reset)

    def configChanged(self, event):
        if self._disposed:
            return
        for change in event.Changes:
            if change.Accessor == 'DefaultHandler':
                self._view.initOption(*self._model.changeDefaultHandler(change.Element))
                self._handler.reset(self._model.getLoggerData())
                break
            if change.Accessor == 'LogLevel':
                self._view.initOption(*self._model.changeLogLevel())
                break

    def onRestartChanged(self, _needed):
        if self._disposed:
            return
        self._view.setRestartMsg(self._model.getRestartMsg())

# ManagerJob methods
    def wakeUp(self):
        self._view.toFront()

    def terminate(self, _desktop):
        self._close()

# XCloseListener
    def queryClosing(self, _source, _ownership):
        self._disposed = True
        self._dispose()

    def notifyClosing(self, source):
        source.removeCloseListener(self._listener)
        self._listener = None
        self._view.dispose()

    def logInfos(self):
        self._model.logInfos()

    def clearLog(self):
        self._model.clearLogger()
        self._handler.reset(self._model.getLoggerData())

    def showOptions(self, state, msg=None):
        if not state:
            msg = self._model.saveOptions(*self._view.getLogOptions())
        self._view.showOptions(state, msg)

    def closeLog(self):
        self._close()

    def _close(self):
        self._disposed = True
        self._view.close()

    def _dispose(self):
        self._view.enableButtons(False)
        self._model.removeLogHandler(self._handler)
        self._handler.dispose()
        self._handler = None
        if self._custom:
            self._model.removeLogHandler(self._custom)
            self._custom.dispose()
            self._custom = None
        self._model.removeChangeListener()
        Restart.removeObserver(self.onRestartChanged)
        self._model.saveWindowPosSize(self._view.getWindowPosSize())
        if self._job:
            self._job.removeManager(self._model.getLoggerName())
        if self._dispatch:
            notifyDispatch(self._job, self._dispatch)
