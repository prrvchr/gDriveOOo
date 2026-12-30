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

from com.sun.star.ucb.ConnectionMode import OFFLINE
from com.sun.star.ucb.ConnectionMode import ONLINE

from .base.book import Book

from ..lib.user import User as UserBase

from ..unotool.helper import getConnectionMode

from .helper import getSqlException
from .helper import getUserId
from .helper import getUserSchema

from ..configuration import g_extension


class User(UserBase):
    def __init__(self, ctx, source, logger, database, provider, scheme, url, server, name, pwd=''):
        super().__init__(ctx)
        logger.logr(INFO, 60101, name)
        self._password = pwd
        self._sessions = []
        logger.logr(INFO, 60102, name)
        metadata, args = database.selectUser(server, name)
        new = metadata is None
        if not new:
            logger.logr(INFO, 60103, name)
            request = provider.getRequest(url, name)
            if request is None:
                raise getSqlException(ctx, source, 10003, 60106, name, g_extension)
        else:
            logger.logr(INFO, 60104, name)
            if self._isOffLine(server):
                raise getSqlException(ctx, source, 10005, 60107, server)
            request = provider.getRequest(url, name)
            if request is None:
                raise getSqlException(ctx, source, 10003, 60106, name, g_extension)
            metadata, args = provider.insertUser(database, request, scheme, server, name, pwd)
            if metadata is None:
                raise getSqlException(ctx, source, 10006, 60108, name)
            database.createUser(getUserSchema(metadata), getUserId(metadata), name, '')
        self._request = request
        self._metadata = metadata
        books = (Book(new, **kwargs) for kwargs in args)
        self._books = {book.Uri: book for book in books}
        logger.logr(INFO, 60105, name)

    @property
    def Name(self):
        return self._metadata.get('Name')

    @property
    def Id(self):
        return getUserId(self._metadata)

    @property
    def Uri(self):
        return self._metadata.get('Uri')

    @property
    def Scheme(self):
        return self._metadata.get('Scheme')

    @property
    def Server(self):
        return self._metadata.get('Server')

    @property
    def Path(self):
        return self._metadata.get('Path')

    @property
    def Password(self):
        return self._password

    @property
    def BaseUrl(self):
        return self.Scheme + self.Server + self.Path

    @property
    def Request(self):
        return self._request

    def isOnLine(self):
        return self._isOnLine(self.Server)

    def isOffLine(self):
        return self._isOffLine(self.Server)

# Procedures called by DataSource
    def getName(self):
        return self.Name

    def getPassword(self):
        password = ''
        return password

    def getSchema(self):
        return getUserSchema(self._metadata)

    def hasBook(self, uri):
        return uri in self._books

    def getBooks(self):
        return self._books.values()

    def getBook(self, uri):
        return self._books[uri]

    def setNewBook(self, uri, **kwargs):
        book = Book(True, **kwargs)
        self._books[uri] = book
        return book

    def hasSession(self):
        return len(self._sessions) > 0

    def addSession(self, session):
        self._sessions.append(session)

    def removeSession(self, session):
        if session in self._sessions:
            self._sessions.remove(session)

    def unquoteUrl(self, url):
        return self.Request.unquoteUrl(url)

    def _isOffLine(self, server):
        return getConnectionMode(self._ctx, server) != ONLINE

    def _isOnLine(self, server):
        return getConnectionMode(self._ctx, server) != OFFLINE
