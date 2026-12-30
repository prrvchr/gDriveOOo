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
from .dbinit import getFunctions
from .dbinit import getDefaultPrivileges
from .dbinit import getProcedures
from .dbinit import getStaticTables
from .dbinit import getViews
from .dbinit import getViewPrivileges

from .dbinit import getOptions


class DBSetup(DBTask):
    def __init__(self, ctx, user='', pwd=''):
        super().__init__(ctx, getDataBasePath(ctx), getDataBaseName(), user, pwd, ifexist='false', shutdown='true')

    def _getSetupSteps(self, ctx, count=False):
        yield self._getStepCreateStaticTables(getStaticTables())
        if count or self._statics:
            yield self._getStepCreateStaticIndexes()
            yield self._getStepCreateStaticForeignKeys(getForeignKeys())
            yield self._getStepSetStaticTable(ctx)
            yield self._getStepCreateTables()
            yield self._getstepCreateIndexes()
            yield self._getstepCreateForeignKeys()
            yield self._getstepCreateRoleAndPrivileges(getDefaultPrivileges)
            yield self._getStepCreateFunctions(ctx, getFunctions(), getOptions())
            yield self._getStepGrantFunctionPrivileges(ctx, getFunctions(), getOptions())
            yield self._getStepCreateViews(ctx, getViews)
            yield self._getstepCreateRoleAndPrivileges(getViewPrivileges)
            yield self._getStepCreateProcedures(ctx, getProcedures(), getOptions())
            yield self._getStepGrantProcedurePrivileges(ctx, getProcedures(), getOptions())
            self._created = not count
