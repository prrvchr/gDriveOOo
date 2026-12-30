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

from com.sun.star.sdbc import SQLException

from .setup.setupcheck import Check

from .jdbcdriver.configuration import g_extension
from .jdbcdriver.configuration import g_identifier
from .jdbcdriver.configuration import g_version


def getExtensions():
    return {g_identifier: (g_extension, g_version)}


def getSetupState(ctx):
    return Check.getState(ctx, extensions=getExtensions())


def getException(logger, source, code, exc, state, resource, *args):
    error = SQLException()
    error.ErrorCode = code
    error.NextException = exc
    error.SQLState = logger.resolveString(state)
    error.Message = logger.resolveString(resource, *args)
    error.Context = source
    return error
