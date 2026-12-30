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

from com.sun.star.logging.LogLevel import INFO
from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.sdb.CommandType import QUERY

from .configuration import g_identifier
from .configuration import g_group
from .configuration import g_compact

from .database import DataBase
from .provider import Provider
from .user import User
from .replicator import Replicator

from .listener import EventListener
from .listener import TerminateListener

from .unotool import getDesktop

import traceback


class DataSource(unohelper.Base):
    def __init__(self, ctx):
        self._ctx = ctx
        self._users = {}
        self._connections = 0
        self._listener = EventListener(self)
        self._provider = Provider(ctx)
        self._database = DataBase(ctx)
        self._replicator = Replicator(ctx, self._database, self._provider, self._users)
        listener = TerminateListener(self._replicator)
        desktop = getDesktop(ctx)
        desktop.addTerminateListener(listener)

    def getConnection(self, user, password):
        connection = self._database.getConnection(user, password)
        connection.addEventListener(self._listener)
        self._connections += 1
        return connection

    def stopReplicator(self):
        if self._connections > 0:
            self._connections -= 1
        print("DataSource.disposeConnection() %s" % self._connections)
        if self._connections == 0:
            self._replicator.stop()

    def setUser(self, name, password):
        if name not in self._users:
            user = User(self._ctx, self._database, self._provider, name, password)
            self._users[name] = user
        # User has been initialized and the connection to the database is done...
        # We can start the database replication in a background task.
        self._replicator.start()
