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

from .helper import getWindowHeight
from .helper import setWindowHeight

from ..config.configuration import g_offset


class Factory():
    def __init__(self, frame, layout):
        self._frame = frame
        self._point = getWindowHeight(frame, layout.size.Height, g_offset)
        self._indicators = []

    def createIndicator(self):
        indicator = self._frame.createStatusIndicator()
        self._indicators.append(indicator)
        setWindowHeight(self._frame, self._point)
        return indicator

    def resetIndicator(self, indicator):
        if indicator in self._indicators:
            self._indicators.remove(indicator)
            setWindowHeight(self._frame, self._point, -1)

    def dispose(self):
        for indicator in self._indicators:
            indicator.end()
        self._indicators.clear()
        self._frame = None
