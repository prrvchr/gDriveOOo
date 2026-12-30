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

from com.sun.star.logging.LogLevel import INFO

from com.sun.star.sdbc import SQLException

from com.sun.star.uno import Exception as UnoException

from .database import DataBase

from .provider import Provider

from .setup.setupcheck import Check

from .card.listener import EventListener

from .lib.users import Users

from .card.user import User

from .card.listener import TerminateListener

from .card.helper import getSqlException

from .replicator.helper import startReplicator

from .unotool.helper import getDesktop

from .dbinit import getDataSourceUrl

from .helper import getExtensions

from .jdbcdriver.configuration import g_java
from .jdbcdriver.configuration import g_script

from .configuration import g_extension
from .configuration import g_protocol


class DataSource():
    def __init__(self, ctx, logger, source):
        logger.logr(INFO, 50101)
        self._ctx = ctx
        self._maps = {}
        database = DataBase(ctx, logger=logger)
        provider = Provider(ctx, database, source)
        self._users = Users()
        self._database = database
        self._provider = provider
        self._listener = TerminateListener(self)
        getDesktop(ctx).addTerminateListener(self._listener)
        logger.logr(INFO, 50102)

    @property
    def DataBase(self):
        return self._database

# Procedures called by EventListener
    def closeConnection(self, name, session):
        user = self._users.getUser(name)
        if user:
            user.removeSession(session)

# Procedures called by DispatchListener
    def dispatchFinished(self, notification):
        print("DataSource.dispatchFinished() state: %s - result: %s" % (notification.State, notification.Result))

# Procedures called by Driver
    def getAdminConnection(self):
        return self._database.getConnection()

    def getConnection(self, source, logger, url, scheme, server, username, pwd=''):
        uri = self._provider.getUserUri(server, username)
        name = self._maps.get(uri)
        user = self._users.getUser(name) if name is not None else None

        if user is not None:
            if not user.Request.isAuthorized():
                raise getSqlException(self._ctx, source, 10004, 50201, name, g_extension)
        else:
            user = User(self._ctx, source, logger, self._database, self._provider, scheme, url, server, username, pwd)
            name = user.Name

        if user.isOnLine():
            try:
                self._provider.initAddressbooks(self._database, user)
            except UnoException as ex:
                e = getSqlException(self._ctx, source, 10004, 50202, name, g_extension)
                e.NextException = ex
                raise e

        connection = self._database.getConnection(user=name, infos=self._getUserInfos(name))
        # XXX: New users are cached only if the connection is successful.
        if uri not in self._maps:
            self._users.addUser(user)
            self._maps[uri] = name

        session = self._database.getSessionId(connection)
        user.addSession(session)
        # User and/or AddressBooks has been initialized and the connection to the database is done...
        # We can start the database replication in a background task.
        connection.addEventListener(EventListener(name, session, self.closeConnection))
        startReplicator(self._ctx, users=self._users)
        return connection

    def _getUserInfos(self, user):
        return {'Url': f'{g_protocol}:{user}'}

    # called from XTerminateListener
    def dispose(self):
        if self._listener:
            getDesktop(self._ctx).removeTerminateListener(self._listener)
            self._listener = None
        for user in self._users.getUsers():
            user.dispose()
        self.DataBase.shutdownDataBase()

    @classmethod
    def checkSetup(cls, ctx, source):
        java = g_extension, g_java, g_script
        database = getDataSourceUrl(ctx)
        state = Check.getState(ctx, database=database, java=java, python=True, extensions=getExtensions())
        if not state.runnable:
            raise SQLException(state.getMessage(ctx), source, '08001', state.code, None)
