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


class Cancel():
    def __init__(self):
        self._cancel = False
        self._disposed = False

    def isSet(self):
        return self._cancel or self._disposed

    def set(self, disposed=False):
        self._cancel = True
        self._disposed |= disposed

    def reset(self):
        self._cancel = False

    def isDisposed(self):
        return self._disposed
