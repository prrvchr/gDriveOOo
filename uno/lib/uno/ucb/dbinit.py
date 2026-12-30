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

from com.sun.star.sdbc.ColumnValue import NO_NULLS
from com.sun.star.sdbc.ColumnValue import NULLABLE

from com.sun.star.sdbc.DataType import INTEGER
from com.sun.star.sdbc.DataType import VARCHAR

from com.sun.star.sdbc import KeyRule

from com.sun.star.sdbcx import CheckOption
from com.sun.star.sdbcx import PrivilegeObject

from .dbtool.dbinit import getPrivileges

from .dbtool.helper import getConnectionUrl
from .dbtool.helper import getTablePrivileges

from .dbqueries import getSqlQuery

from .ucp.configuration import g_ucbprefix
from .ucp.configuration import g_ucbsuffix
from .ucp.configuration import g_ucbfolder
from .ucp.configuration import g_ucbfile

from .config.configuration import g_sep

from .dbtool.configuration import g_folder

from .dbtool.configuration import g_catalog
from .dbtool.configuration import g_schema
from .dbtool.configuration import g_role

from .configuration import g_scheme
from .configuration import g_ucpfolder


def getDataBaseName():
    return g_scheme


def getDataBasePath(ctx):
    return getConnectionUrl(ctx, g_folder + g_sep)


def getDataBaseUrl(ctx):
    return getDataBasePath(ctx) + g_scheme


def getDataSourceUrl(ctx):
    return getDataBaseUrl(ctx) + '.odb'


def getStaticTables():
    yield 'Privileges',      {'CatalogName': g_catalog,                  # noqa
                              'SchemaName':  g_schema,                   # noqa
                              'Type':        'TEXT TABLE',               # noqa
                              'Columns': ({'Name': 'Table',
                                           'TypeName': 'INTEGER',
                                           'Type': INTEGER,
                                           'IsNullable': NO_NULLS},
                                          {'Name': 'Column',
                                           'TypeName': 'INTEGER',
                                           'Type': INTEGER,
                                           'IsNullable': NULLABLE,
                                           'DefaultValue': 'NULL'},
                                          {'Name': 'Role',
                                           'TypeName': 'VARCHAR',
                                           'Type': VARCHAR,
                                           'Scale': 100,
                                           'IsNullable': NO_NULLS},
                                          {'Name': 'Privilege',
                                           'TypeName': 'INTEGER',
                                           'Type': INTEGER,
                                           'IsNullable': NO_NULLS})}


def getForeignKeys():
    yield (f'{g_catalog}.{g_schema}.Privileges', 'Table',  f'{g_catalog}.{g_schema}.Tables',  'Table',  KeyRule.CASCADE, KeyRule.CASCADE)  # noqa
    yield (f'{g_catalog}.{g_schema}.Privileges', 'Column', f'{g_catalog}.{g_schema}.Columns', 'Column', KeyRule.CASCADE, KeyRule.CASCADE)


def getFunctions():
    for name in ('GetIsFolder', 'GetContentType', 'GetUniqueName'):
        yield name


def getDefaultPrivileges(statement):
    yield from getTablePrivileges(statement, getPrivileges())


def getViews(ctx, _connection):
    yield from _getViews(ctx, _getViewNames(), 'get%sViewCommand', getOptions(), CheckOption.CASCADE)


def getViewPrivileges(_statement):
    yield from _getViewOptions(_getViewNames(), PrivilegeObject.TABLE, g_role, 1)


def getProcedures():
    for name in ('GetItem',
                 'UpdatePushItems',
                 'GetPushItems',
                 'GetPushProperties',
                 'GetItemParentIds',
                 'InsertUser',
                 'MergeItem',
                 'InsertItem',
                 'UpdateNewItemId'):
        yield name


def getOptions():
    return {'Users':     f'{g_catalog}.{g_schema}."Users"',        # noqa
            'Items':     f'{g_catalog}.{g_schema}."Items"',        # noqa
            'Parents':   f'{g_catalog}.{g_schema}."Parents"',      # noqa
            'Child':     f'{g_catalog}.{g_schema}."Child"',        # noqa
            'Twin':      f'{g_catalog}.{g_schema}."Twin"',         # noqa
            'Duplicate': f'{g_catalog}.{g_schema}."Duplicate"',    # noqa
            'Path':      f'{g_catalog}.{g_schema}."Path"',         # noqa
            'Children':  f'{g_catalog}.{g_schema}."Children"',     # noqa
            'Role':      g_role,                                   # noqa
            'Separator': g_sep,                                    # noqa
            'UcbFolder': g_ucbfolder,                              # noqa
            'UcbFile':   g_ucbfile,                                # noqa
            'UcpFolder': g_ucpfolder,                              # noqa
            'Prefix':    g_ucbprefix,                              # noqa
            'Suffix':    g_ucbsuffix}                              # noqa


def _getViews(ctx, items, command, options, *option):
    for catalog, schema, name in items:
        yield catalog, schema, name, getSqlQuery(ctx, command % name, options), *option


def _getViewNames(catalog=g_catalog, schema=g_schema):
    for name in ('Child',
                 'Twin',
                 'Duplicate',
                 'Path',
                 'Children'):
        yield catalog, schema, name


def _getViewOptions(items, *options):
    for catalog, schema, name in items:
        yield catalog, schema, name, *options
