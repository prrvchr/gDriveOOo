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

from ..setup.setupcheck import Check

from ..dbinit import getDataSourceUrl

from ..dbtool.helper import getSqlException as getException

from ..logger.helper import getLogger

from ..helper import getExtensions

from ..dbtool.configuration import g_dotcode

from ..jdbcdriver.configuration import g_java
from ..jdbcdriver.configuration import g_script

from ..configuration import g_basename
from ..configuration import g_defaultlog
from ..configuration import g_extension


def getSetupState(ctx):
    database = getDataSourceUrl(ctx)
    java = g_extension, g_java, g_script
    return Check.getState(ctx, database=database, java=java, python=True, extensions=getExtensions())


def getUserId(metadata):
    return metadata.get('User')


def getUserSchema(metadata):
    # FIXME: We need to replace the dot for schema name
    # FIXME: g_dotcode is used in database procedure too...
    return metadata.get('Name').replace('.', chr(g_dotcode))


def getSqlException(ctx, source, state, resource, *args):
    logger = getLogger(ctx, g_defaultlog, g_basename)
    return getLogException(logger, source, state, resource, *args)


def getLogException(logger, source, state, resource, *args):
    status = logger.resolveString(state)
    msg = logger.resolveString(resource, *args)
    logger.logrp(SEVERE, resource, msg)
    return getException(status, resource, msg, source)
