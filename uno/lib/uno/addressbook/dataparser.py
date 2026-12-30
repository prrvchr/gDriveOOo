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

#from com.sun.star.auth import XRestDataParser

from .unolib import KeyMap
from .unotool import getNamedValue


class DataParser(unohelper.Base):
    def __init__(self, database, provider, method):
        self.provider = provider
        self.map = database.getFieldsMap(method, True)
        self.keys = self.map.getKeys()
        self.DataType = 'Json'

    def parseResponse(self, pairs):
        data = KeyMap()
        for key, value in pairs:
            if value is None:
                continue
            if key in self.keys:
                map = self.map.getValue(key)
                k = map.getValue('Map')
                v = self.provider.transform(k, value)
                data.setValue(k, v)
        return data if data.Count else None
