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

from queue import SimpleQueue


class Indicators():
    def __init__(self, text, cancel, indicator=None):
        self._text = text
        self._cancel = cancel
        self._indicators = set()
        self._queue = SimpleQueue()
        if indicator:
            self.addIndicator(indicator)

    def init(self, total, value):
        if self._cancel.isDisposed():
            return False
        while not self._queue.empty():
            added, indicator = self._queue.get_nowait()
            if added:
                indicator.end()
                indicator.start(self._text, total)
                indicator.setValue(value)
                self._indicators.add(indicator)
            else:
                self._indicators.discard(indicator)
        return value == 0 and self.hasIndicator()

    def hasIndicator(self):
        return len(self._indicators) > 0

    def addIndicator(self, indicator):
        self._queue.put_nowait((True, indicator))

    def removeIndicator(self, indicator):
        self._queue.put_nowait((False, indicator))

    def start(self, text, total):
        if self._cancel.isDisposed():
            return
        for indicator in tuple(self._indicators):
            indicator.end()
            indicator.start(text, total)

    def set(self, text, value):
        if self._cancel.isDisposed():
            return
        for indicator in tuple(self._indicators):
            indicator.setText(text)
            indicator.setValue(value)

    def setValue(self, value):
        if self._cancel.isDisposed():
            return
        for indicator in tuple(self._indicators):
            indicator.setValue(value)

    def end(self):
        indicators = tuple(self._indicators)
        self._indicators.clear()
        if self._cancel.isDisposed():
            return
        for indicator in indicators:
            indicator.end()
