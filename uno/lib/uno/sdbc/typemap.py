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

from com.sun.star.container import XNameAccess

from com.sun.star.container import NoSuchElementException


class TypeMap(unohelper.Base,
              XNameAccess):

    def __init__(self, typemap, typeclass):
        self._typemap = typemap
        self._typeclass = typeclass

# XNameAccess
    def getByName(self, name):
        if not self.hasByName(name):
            raise NoSuchElementException()
        return self._typemap[name]

    def getElementNames(self):
        names = self._typemap.keys()
        return tuple(names)

    def hasByName(self, name):
        return name in self._typemap

    def getElementType(self):
        return self._typeclass

    def hasElements(self):
        return len(self._typemap) > 0
