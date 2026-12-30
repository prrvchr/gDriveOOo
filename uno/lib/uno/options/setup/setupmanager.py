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

from .setupmodel import SetupModel

from .setupview import SetupView


class SetupManager():
    def __init__(self, ctx, window, handler, config):
        self._model = SetupModel(ctx, config)
        self._view = SetupView(ctx, window, handler, self._model.getViewData())

    def init(self):
        self._view.initView(*self._model.getInitData())

    def dispose(self):
        self._view.dispose()

    def getLayout(self):
        return self._view.getLayout()

    def getSetupMode(self):
        return self._view.getSetupMode()

    def saveSetting(self):
        return self._model.saveSetting(self._view.getSetupMode())
