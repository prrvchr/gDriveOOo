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


class OptionManager():
    def __init__(self, ctx, window, restart, config, mode=0):
        self._model = OptionModel(config, restart)
        self._view = OptionView(ctx, window, OptionHandler(self))
        self._logmanager = LogManager(ctx, self._view.getFrame(), restart, mode)
        self._view.getLayout().addLayout(self._logmanager.getLayout())

    def init(self, state):
        self._logmanager.init()
        self._view.initView(*self._model.getInitData(state))

    def refresh(self, state):
        self._view.refreshView(*self._model.getRefreshData(state))

# OptionManager setter methods
    def dispose(self):
        self._logmanager.dispose()
        self._view.dispose()

# OptionManager getter methods
    def getLayout(self):
        return self._view.getLayout()

    def getConfigApiLevel(self):
        return self._model.getConfigApiLevel()

# OptionManager setter methods
    def saveSetting(self):
        changed = self._logmanager.saveSetting()
        changed |= self._model.saveSetting()
        return changed

    def loadSetting(self):
        self._logmanager.loadSetting()

    def setJavaLogger(self, mode):
        self._logmanager.setJavaLogger(mode)

    def setApiLevel(self, level):
        enabled = self._model.setApiLevel(level)
        self._view.enableResultSetType(enabled)
        self._view.enableCachedRowSet(enabled)

    def setResultSetType(self, level):
        enabled = self._model.setResultSetType(level)
        self._view.enableCachedRowSet(enabled)

    def setCachedRowSet(self, state):
        self._model.setCachedRowSet(state)

    def setSystemTable(self, state):
        self._model.setSystemTable(state)
