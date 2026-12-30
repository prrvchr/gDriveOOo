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


class Progress():
    def __init__(self, progress, label, /, start=True, finish=True):   # noqa
        self._progress = progress
        self._label = label
        self._start = start
        self._finish = finish

    def start(self, text, value):
        if self._start:
            if self._progress:
                self._progress.ProgressValue = 0
                self._progress.ProgressValueMax = int(value)

            if self._label:
                self._label.Text = text

    def setValue(self, value):
        if self._progress:
            self._progress.ProgressValue = int(value)

    def setText(self, text):
        if self._label:
            self._label.Text = text

    def end(self):
        if self._finish:
            if self._progress:
                self._progress.ProgressValue = 0
            if self._label:
                self._label.Text = ''
