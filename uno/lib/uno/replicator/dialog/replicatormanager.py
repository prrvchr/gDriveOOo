#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-25 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   Permission is hereby granted, free of charge, to any person obtaining            ║
║   a copy of this software and associated documentation files (the "Software"),     ║
║   to deal in the Software without restriction, including without limitation        ║
║   the rights to use, copy, modify, merge, publish, distribute, sublicense,         ║
║   and/or sell copies of the Software, and to permit persons to whom the Software   ║
║   is furnished to do so, subject to the following conditions:                      ║
║                                                                                    ║
║   The above copyright notice and this permission notice shall be included in       ║
║   all copies or substantial portions of the Software.                              ║
║                                                                                    ║
║   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,                  ║
║   EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES                  ║
║   OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.        ║
║   IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY             ║
║   CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,             ║
║   TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE       ║
║   OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.                                    ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

from com.sun.star.logging.LogLevel import INFO

from com.sun.star.frame import TerminationVetoException

from com.sun.star.util import CloseVetoException

from .replicatormodel import ReplicatorModel

from .replicatorview import ReplicatorView

from .replicatorhandler import ReplicatorListener

from .replicatorhandler import ReplicatorHandler

from ...database import DataBase

from ...logger.logwrapper import LogWrapper

from ...logger.loggerpool import LoggerPool

from ...runner.cancel import Cancel

from ...runner.runner import Runner

from ...synchronize import Synchronize

from ...unotool.callback import CallBack

from ...unotool.jobmanager import JobManager

from ...dbtool.helper import currentDateTimeInTZ

from ...logger.helper import showLogger

from ...unotool.helper import getCallBack
from ...unotool.helper import getWindowPosSize

from ...configuration import g_synclog

from threading import Timer


class ReplicatorManager(JobManager):
    def __init__(self, ctx, job, users=None, dispatch=None, **_kwargs):
        super().__init__(ctx)
        self._job = job
        self._users = users
        self._dispatch = dispatch
        self._timer = None
        self._started = False
        self._running = False
        self._pending = False
        self._cancel = Cancel()
        self._indicator = None
        self._model = ReplicatorModel(ctx)
        self._listener = ReplicatorListener(ctx, self)
        self._view = ReplicatorView(ctx, ReplicatorHandler(ctx, self), self._listener, *self._model.getViewData())
        self._logger = LogWrapper(ctx, g_synclog, 'Replicator')
        self._database = DataBase(ctx, logger=self._logger)
        self._callback = CallBack(self._startReplicator)
        self._asyncCall = getCallBack(ctx)
        self._start()

# ManagerJob methods
    def wakeUp(self):
        if self._cancel.isSet():
            return
        self._view.toFront()
        if self._running:
            # A replication is already running, we are requesting
            # an immediate follow-on process upon its completion.
            self._pending = True
        else:
            # Waiting on the timer: cancel it and start immediately
            self._start()

    def terminate(self, desktop):
        self._shutDown()
        if self._running:
            self._desktop = desktop
            raise TerminationVetoException("Replication in progress", self._job)
        self._close()

# XCloseListener
    def queryClosing(self, _source, _ownership):
        self._shutDown()
        if self._running:
            raise CloseVetoException("Replication in progress", self._job)
        self._dispose()

    def notifyClosing(self, source):
        source.removeCloseListener(self._listener)
        self._view.dispose()
        if self._desktop:
            desktop = self._desktop
            self._desktop = None
            self._asyncCall.addCallback(CallBack(desktop.terminate), None)

    def viewLog(self):
        logger = LoggerPool(self._ctx).getNamedLogger(g_synclog)
        showLogger(self._ctx, Name=g_synclog, Logger=logger)

    def closeReplicator(self):
        self._shutDown()
        if not self._running:
            self._close()

    def onReplicatorEnd(self, success=True, _error=None):
        self._running = False
        if self._indicator:
            self._view.resetIndicator(self._indicator)
            self._indicator = None
        if self._cancel.isSet():
            self._logger.logr(INFO, 10201)
            self._close()
        else:
            self._view.setLabelState(self._model.getLabelState(0))
            if not success:
                # Force window to front on error even if CheckBox1 is unchecked
                self._view.getWindow().toFront()
            if self._pending:
                self._pending = False
                self._start()
            elif self._users.hasSession():
                self._start(self._model.getTimeout())
            else:
                self._logger.logr(INFO, 10202)
                self.closeReplicator()

    def _startReplicator(self, timestamp):
        if self._running or self._cancel.isSet():
            return
        if not self._users.hasSession():
            self._logger.logr(INFO, 10102)
            self.closeReplicator()
            return
        if not self._started:
            self._started = True
            self._logger.logr(INFO, 10101)
        self._running = True
        self._cancelTimer()
        self._view.setLabelState(self._model.getLabelState(1))
        self._indicator = self._view.getIndicator()
        task = Synchronize(self._ctx, self.onReplicatorEnd, self._database, self._users,
                           logger=self._logger, source=self._job, end=timestamp)
        runner = Runner(self._ctx, task, self._cancel, self._indicator, self._logger)
        runner.start()

    def _close(self):
        self._view.close()

    def _shutDown(self):
        if self._cancel.isSet():
            return
        self._cancel.set()
        self._view.enableButtons(False)
        self._view.setLabelState(self._model.getLabelState(2))
        self._cancelTimer()

    def _dispose(self):
        self._model.savePosSize(getWindowPosSize(self._view.getWindow()))
        self._model.saveSetting(self._view.getViewData())
        if self._database:
            self._database.dispose()
            self._database = None
        if self._job:
            self._job.removeManager()
            self._job = None

    def _cancelTimer(self):
        if self._timer:
            self._timer.cancel()
            self._timer = None

    def _start(self, delay=0.5):
        self._cancelTimer()
        self._timer = Timer(delay, self._call)
        self._timer.daemon = True
        self._timer.start()

    def _call(self):
        timestamp = currentDateTimeInTZ()
        self._users.drainEvents(self._ctx)
        self._asyncCall.addCallback(self._callback, timestamp)
