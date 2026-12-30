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

import unohelper

from com.sun.star.frame import XDispatchResultListener

import traceback


class DispatchListener(unohelper.Base,
                       XDispatchResultListener):
    def __init__(self, manager):
        self._manager = manager

    # XDispatchResultListener
    def dispatchFinished(self, notification):
        try:
            self._manager.dispatchFinished(notification)
        except Exception:
            print("DispatchListener.dispatchFinished() ERROR: %s" % traceback.format_exc())

    def disposing(self, source):
        pass
