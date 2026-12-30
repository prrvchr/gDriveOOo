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

from com.sun.star.ucb import XContentIdentifier

from ..configuration import g_scheme


class Identifier(unohelper.Base,
                 XContentIdentifier):
    def __init__(self, url):
        self._url = url

    # XContentIdentifier
    def getContentIdentifier(self):
        return self._url

    def getContentProviderScheme(self):
        return g_scheme
