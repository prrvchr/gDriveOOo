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

from com.sun.star.task import XJobListener

import traceback


class EventListener(unohelper.Base,
                    XEventListener):
    def __init__(self, name, session, callback):
        self._name = name
        self._session = session
        self._callback = callback

# XEventListener
    def disposing(self, _event):
        try:
            self._callback(self._name, self._session)
            self._callback = None
        except Exception:
            print("EventListener.disposing() Error: %s" % traceback.format_exc())


class TerminateListener(unohelper.Base,
                        XTerminateListener):
    def __init__(self, datasource):
        self._datasource = datasource

    def queryTermination(self, event):
        pass

    def notifyTermination(self, _event):
        if self._datasource is not None:
            self._datasource.dispose()
            self._datasource = None

    def disposing(self, _event):
        self._datasource = None


class JobListener(unohelper.Base,
                  XJobListener):
    def __init__(self, caller):
        self._caller = caller

# XJobListener
    def jobFinished(self, job, result):
        try:
            self._caller.jobFinished(job, result)
        except Exception:
            print("JobListener.jobFinished() Error: %s" % traceback.format_exc())

    def disposing(self, source):
        pass
