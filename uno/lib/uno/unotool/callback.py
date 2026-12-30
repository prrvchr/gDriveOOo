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

from com.sun.star.awt import XCallback


class CallBack(unohelper.Base,
               XCallback):
    def __init__(self, call, *args, **kwargs):
        self._call = call
        self._args = args
        self._kwargs = kwargs

    def notify(self, data):
        if data is None:
            self._call(*self._args, **self._kwargs)
        else:
            self._call(*self._args, data, **self._kwargs)
