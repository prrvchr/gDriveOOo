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

from ..config.configuration import State

from ..unotool.helper import getConfiguration

from ..configuration import g_identifier


class OptionsModel():
    def __init__(self, ctx):
        self._ctx = ctx
        self._config = getConfiguration(ctx, g_identifier, True)

# OptionsModel getter methods
    def getConfig(self):
        return self._config

    def getRefreshData(self, state, restart):
        code = State.RESTART if state.code == State.OK and restart else state.code
        return state.getMessageUrl(self._ctx, code)
