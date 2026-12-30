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

from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.uno import Exception as UnoException

from .optionmodel import OptionModel
from .optionview import OptionView

from ..logger.logmanager import LogManager

from .optionhandler import OptionHandler

from ...dbtool.helper import getDataSourceConnection

from ...unotool.helper import executeDispatch
from ...unotool.helper import getDesktop
from ...unotool.helper import getFilePicker


class OptionManager():
    def __init__(self, ctx, window, logger, restart, config):
        self._ctx = ctx
        self._logger = logger
        self._model = OptionModel(ctx, config)
        self._view = OptionView(ctx, window, OptionHandler(self), *self._model.getViewData())
        self._logmanager = LogManager(ctx, self._view.getFrame(), restart)

    def getLayout(self):
        return self._view.getLayout().addLayout(self._logmanager.getLayout())

    def init(self, state):
        self._logmanager.init()
        self._view.initView(*self._model.getInitData(state))
        if state.java and state.database:
            try:
                url = self._model.getDatasourceUrl()
                connection = getDataSourceConnection(self._ctx, url)
            except UnoException as e:
                self._logger.logr(SEVERE, 60101, e.Message)
            else:
                connection.close()

    def refresh(self, state):
        self._view.refreshView(self._model.getRefreshData(state))

    def dispose(self):
        self._logmanager.dispose()
        self._view.dispose()

    def saveSetting(self):
        changed = self._model.saveSetting(*self._view.getViewData())
        changed |= self._logmanager.saveSetting()
        return changed

    def enableShare(self, enabled):
        self._view.enableShare(enabled)

    def enableSync(self, enabled):
        self._view.enableSync(enabled, self._model.getState())

    def setReset(self, enabled):
        self._view.enableResetFile(enabled)

    def viewData(self):
        url = self._model.getDatasourceUrl()
        getDesktop(self._ctx).loadComponentFromURL(url, '_default', 0, ())

    def viewFile(self):
        fp = getFilePicker(self._ctx)
        fp.setDisplayDirectory(self._model.getFileUrl())
        fp.execute()
        fp.dispose()

    def download(self):
        self._view.setStep(1)

    def upload(self):
        self._view.setStep(2)

    def spinUp(self, index):
        self._view.setChunk(index, self._view.getChunk(index) * 2)

    def spinDown(self, index):
        self._view.setChunk(index, self._view.getChunk(index) / 2)

    def enableMacro(self, enabled):
        self._view.enableCustomize(enabled)

    def customizeMenu(self):
        executeDispatch(self._ctx, '.uno:ConfigureDialog')

    def getDataSourceUrl(self):
        return self._model.getDatasourceUrl()
