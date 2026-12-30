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


class User:
    def __init__(self, ctx):
        self._ctx = ctx
        self._disposed = False

    @property
    def Name(self):
        raise NotImplementedError

    def hasSession(self):
        raise NotImplementedError

    def clearSession(self):
        pass

    def isDisposed(self):
        return self._disposed

    def dispose(self):
        self._disposed = True
