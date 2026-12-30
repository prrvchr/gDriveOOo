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

from .dbtool.dbtask import DBTask

from .dbinit import getDataBaseName
from .dbinit import getDataBasePath
from .dbinit import getForeignKeys
from .dbinit import getProcedures
from .dbinit import getStaticTables
from .dbinit import getViews

from .configuration import g_protocol


class DBSetup(DBTask):
    def __init__(self, ctx, user='', pwd=''):
        url = g_protocol + ':admin'
        super().__init__(ctx, getDataBasePath(ctx), getDataBaseName(), user, pwd, ifexist='false', shutdown='true', Url=url)

    def _getSetupSteps(self, ctx, count=False):
        yield self._getStepCreateStaticTables(getStaticTables())
        if count or self._statics:
            yield self._getStepCreateStaticIndexes()
            yield self._getStepCreateStaticForeignKeys(getForeignKeys())
            yield self._getStepSetStaticTable(ctx)
            yield self._getStepCreateTables()
            yield self._getstepCreateIndexes()
            yield self._getstepCreateForeignKeys()
            yield self._getStepCreateProcedures(ctx, getProcedures())
            yield self._getStepCreateViews(ctx, getViews)
            self._created = not count
