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

from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.uno import Exception as UnoException

from ..unotool.helper import createService
from ..unotool.helper import getConfiguration

from ..jdbcdriver.configuration import g_service as jdbc

from ..configuration import g_identifier
from ..configuration import g_service as embedded

import traceback


class OptionsModel():
    def __init__(self, ctx, url=None):
        self._ctx = ctx
        self._url = url
        self._config = getConfiguration(ctx, g_identifier, True)

# OptionsModel getter methods
    def getConfig(self):
        return self._config

    def getRefreshData(self, state, restart):
        code = State.RESTART if state.code == State.OK and restart else state.code
        return state.getMessageUrl(self._ctx, code)

    def getDriverVersion(self, logger, apilevel):
        version = 'N/A'
        if self._url:
            driver = None
            try:
                driver = createService(self._ctx, jdbc)
                if driver:
                    connection = driver.connect(self._url, ())
                    version = connection.getMetaData().getDriverVersion()
                    connection.close()
                else:
                    logger.logr(SEVERE, 50101, jdbc, apilevel)
            except UnoException as e:
                logger.logr(SEVERE, 50102, embedded, apilevel, e.Message)
            except Exception as ex:
                logger.logr(SEVERE, 50103, embedded, apilevel, ex.__class__.__name__, traceback.format_exc())
        return version
