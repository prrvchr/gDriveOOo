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

from .card.driver import Driver as DriverBase

from .card.helper import getLogException

from .configuration import g_scheme
from .configuration import g_scope
from .configuration import g_host

import validators


class Driver(DriverBase):
    def _getProtocols(self, url):
        protocols = url.strip().split(':')
        if len(protocols) != 4 or not all(protocols):
            raise getLogException(self._logger, self, 10001, 20401, url)
        return protocols

    def _getConnectionParams(self, protocols, _url, _infos):
        username = protocols[3]
        if not validators.email(username):
            raise getLogException(self._logger, self, 10001, 20503, username)
        return g_scope, g_scheme, g_host, username
