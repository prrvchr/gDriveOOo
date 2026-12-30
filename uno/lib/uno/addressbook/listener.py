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

from com.sun.star.frame import XTerminateListener

from com.sun.star.lang import XEventListener


import traceback


class TerminateListener(unohelper.Base,
                        XTerminateListener):
    def __init__(self, replicator):
        self._replicator = replicator

# XTerminateListener
    def queryTermination(self, event):
        try:
            self._replicator.dispose()
        except Exception as e:
            msg = "TerminateListener Error: %s" % traceback.print_exc()
            print(msg)

    def notifyTermination(self, event):
        pass

    def disposing(self, source):
        pass


class EventListener(unohelper.Base,
                    XEventListener):
    def __init__(self, datasource):
        self._datasource = datasource

# XEventListener
    def disposing(self, source):
        try:
            print("EventListener.disposing() ******************")
            self._datasource.stopReplicator()
        except Exception as e:
            msg = "EventListener Error: %s" % traceback.print_exc()
            print(msg)
