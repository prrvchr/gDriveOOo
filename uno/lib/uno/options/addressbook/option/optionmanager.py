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

from .optionmodel import OptionModel

from .optionview import OptionView

from .optionhandler import OptionHandler

from ..logger.logmanager import LogManager

from ...unotool.helper import createService
from ...unotool.helper import getDesktop

from ...configuration import g_implementation
from ...configuration import g_protocol


class OptionManager():
    def __init__(self, ctx, window, restart, config):
        self._ctx = ctx
        self._model = OptionModel(ctx, config)
        self._view = OptionView(ctx, window, OptionHandler(self), self._model.getViewData())
        self._logmanager = LogManager(ctx, self._view.getFrame(), restart)
        self._model.loadDriver()

    def getLayout(self):
        return self._view.getLayout().addLayout(self._logmanager.getLayout())

    def getDataSourceUrl(self):
        return self._model.getDataSourceUrl()

    def init(self, state):
        self._logmanager.init()
        self._view.initView(*self._model.getInitData(state))
        self._checkDriver()

    def refresh(self, state):
        self._view.refreshView(state)
        self._checkDriver()

    def dispose(self):
        self._logmanager.dispose()
        self._view.dispose()

    def saveSetting(self):
        changed = self._model.saveSetting(*self._view.getViewData())
        changed |= self._logmanager.saveSetting()
        return changed

    def viewData(self):
        getDesktop(self._ctx).loadComponentFromURL(self.getDataSourceUrl(), '_default', 0, ())

    def _checkDriver(self):
        createService(self._ctx, g_implementation).getPropertyInfo(g_protocol, ())
