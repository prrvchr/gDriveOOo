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

from com.sun.star.awt import XMouseListener

from com.sun.star.awt.SystemPointer import ARROW
from com.sun.star.awt.SystemPointer import REFHAND

from com.sun.star.frame import XTerminateListener

from com.sun.star.util import XChangesListener

from com.sun.star.system.SystemShellExecuteFlags import URIS_ONLY

from .helper import createService
from .helper import executeShell


class ChangesListener(unohelper.Base,
                      XChangesListener):
    def __init__(self, callback):
        self._callback = callback

    # XChangesListener
    def changesOccurred(self, event):
        if self._callback:
            self._callback(event)

    def disposing(self, _event):
        self._callback = None


class LinkListener(unohelper.Base,
                   XMouseListener):
    def __init__(self, ctx, control):
        self._ctx = ctx
        self._url = ''
        self._control = control
        self._control.addMouseListener(self)
        self._pointer = createService(ctx, 'com.sun.star.awt.Pointer')

    def setUrl(self, url):
        self._url = url
        self._control.Model.HelpText = url

    def dispose(self):
        if self._control:
            self._control.removeMouseListener(self)
            self._control = None
        if self._pointer:
            self._pointer = None

    # XMouseListener
    def mousePressed(self, event):
        if self._url and event.Buttons == 1:
            executeShell(self._ctx, self._url, flag=URIS_ONLY)

    def mouseEntered(self, _event):
        if self._url and self._pointer and self._control:
            self._pointer.setType(REFHAND)
            self._control.getPeer().setPointer(self._pointer)

    def mouseExited(self, _event):
        if self._url and self._pointer and self._control:
            self._pointer.setType(ARROW)
            self._control.getPeer().setPointer(self._pointer)

    def mouseReleased(self, _event):
        pass

    def disposing(self, _event):
        self._control = None
        self._pointer = None


class TerminateListener(unohelper.Base,
                        XTerminateListener):
    def __init__(self, job):
        self._job = job

    # XTerminateListener
    def queryTermination(self, event):
        if self._job:
            self._job.terminate(event.Source)

    def notifyTermination(self, _event):
        pass

    def disposing(self, _event):
        self._job = None
