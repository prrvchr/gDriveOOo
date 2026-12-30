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

from ..unotool.helper import executeDesktopDispatch
from ..unotool.helper import getResourceLocation

from ..config.configuration import g_jobservice
from ..config.configuration import g_requirements
from ..config.configuration import g_setup

from ..configuration import g_identifier


def showSetup(ctx, listener=None, /, **kwargs):  # noqa
    url = g_jobservice + g_setup
    executeDesktopDispatch(ctx, url, listener, **kwargs)


def getRequirementsUrl(ctx):
    return getResourceLocation(ctx, g_identifier, g_requirements)
