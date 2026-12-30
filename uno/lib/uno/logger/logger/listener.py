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

from com.sun.star.util import XModifyListener

import traceback


class LoggerListener(unohelper.Base,
                     XModifyListener):
    def __init__(self, callback):
        self._callback = callback

    # XModifyListener
    def modified(self, _event):
        try:
            self._callback()
        except Exception:
            print("LoggerListener.modified() ERROR: %s" % traceback.format_exc())

    def disposing(self, event):
        pass
