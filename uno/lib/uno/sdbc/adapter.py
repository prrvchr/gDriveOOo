#!
# -*- coding: utf_8 -*-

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

from com.sun.star.uno import XAdapter

import weakref
import traceback


class Adapter(XAdapter):

    def __init__(self, adapted, references):
        self._adapted = weakref.ref(adapted)
        self._references = references

# XAdapter
    def queryAdapted(self):
        return self._adapted()
    def addReference(self, reference):
        self._references.append(reference)
    def removeReference(self, reference):
        if reference in self._references:
            self._references.remove(reference)
