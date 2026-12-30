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

from com.sun.star.logging.LogLevel import INFO
from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.sdbc import SQLException

from com.sun.star.sdbcx import XDataDefinitionSupplier
from com.sun.star.sdbcx import XCreateCatalog
from com.sun.star.sdbcx import XDropCatalog

from ..driver import Driver as DriverBase


class Driver(DriverBase,
             XDataDefinitionSupplier,
             XCreateCatalog,
             XDropCatalog):

    def __init__(self, ctx, config, lock, level, implementation):
        services = ('com.sun.star.sdbc.Driver', 'com.sun.star.sdbcx.Driver')
        super().__init__(ctx, config, lock, level, implementation, services)

    # XDataDefinitionSupplier
    def getDataDefinitionByConnection(self, connection):
        try:
            self._logger.logr(INFO, 10501)
            data = None
            if connection.supportsService("com.sun.star.sdbcx.DatabaseDefinition"):
                data = connection
            return data
        except SQLException as e:
            self._logger.logr(SEVERE, 10502, e.__class__.__name__, e.Message)
            raise

    def getDataDefinitionByURL(self, url, infos):
        self._logger.logr(INFO, 10601, url)
        data = None
        if self.acceptsURL(url):
            data = self.getDataDefinitionByConnection(self.connect(url, infos))
        return data

    # XCreateCatalog
    def createCatalog(self, _info):
        self._logger.logr(INFO, 10701)

    # XDropCatalog
    def dropCatalog(self, name, _info):
        self._logger.logr(INFO, 10801, name)
