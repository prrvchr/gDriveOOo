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


class Group():
    def __init__(self, new, group, uri, name, token=''):
        self._new = new
        self._id = group
        self._uri = uri
        self._name = name
        self._token = token

    @property
    def Id(self):
        return self._id

    @property
    def Uri(self):
        return self._uri

    @property
    def Name(self):
        return self._name

    @property
    def Token(self):
        return self._token

    def isNew(self):
        return self._new

    def resetNew(self):
        self._new = False

    def isRenamed(self, name):
        return self._name != name

    def setName(self, name):
        self._name = name
