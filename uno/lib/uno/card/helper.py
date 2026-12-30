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

from .unotool.helper import createService
from .unotool.helper import getDesktop

from .oauth20.configuration import g_identifier as g_identifier1
from .oauth20.configuration import g_extension as g_extension1
from .oauth20.configuration import g_version as g_version1

from .jdbcdriver.configuration import g_identifier as g_identifier2
from .jdbcdriver.configuration import g_extension as g_extension2
from .jdbcdriver.configuration import g_version as g_version2

import traceback


def getExtensions():
    return {g_identifier1: (g_extension1, g_version1),
            g_identifier2: (g_extension2, g_version2)}


def _getAvailableStatusIndicator(ctx):
    try:
        frame = getDesktop(ctx).getCurrentFrame()
        if frame and frame.LayoutManager:
            statusbar = frame.LayoutManager.getElement('private:resource/statusbar/statusbar')
            if statusbar and hasattr(statusbar, 'StatusIndicator'):
                return statusbar.StatusIndicator

        factory = createService(ctx, 'com.sun.star.task.StatusIndicatorFactory')
        if factory:
            return factory.createStatusIndicator()
    except Exception:
        print("helper._getAvailableStatusIndicator() ERROR: %s" % traceback.format_exc())
        pass
    return None
