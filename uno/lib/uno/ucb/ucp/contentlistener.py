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

from com.sun.star.ucb import XContentEventListener

import traceback


class ContentListener(unohelper.Base,
                      XContentEventListener):
    def __init__(self, user):
        self._user = user

    # XContentEventListener
    def contentEvent(self, event):
        try:
            print("ContentListener.contentEvent()")
            self._user.updateIdentifier(event)
        except Exception:
            msg = "Error: %s" % traceback.print_exc()
            print(msg)

    def disposing(self, event):
        pass
