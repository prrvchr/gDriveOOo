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

import uno
import unohelper

from com.sun.star.sdbc import XArray


class Array(unohelper.Base,
            XArray):
    def __init__(self, sqltype, data=()):
        self._type = sqltype
        if not isinstance(data, tuple):
            data = tuple(data)
        self._data = data

    # XArray
    def getBaseTypeName(self):
        return self._type

    def getBaseType(self):
        return uno.getConstantByName("com.sun.star.sdbc.DataType.%s" % self._type)

    def getArray(self, _map):
        return self._data

    def getArrayAtIndex(self, _index, _count, _map):
        return self._data

    def getResultSet(self, _map):
        return None

    def getResultSetAtIndex(self, _index, _count, _map):
        return None
