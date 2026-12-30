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

from .helper import getSqlException

from ..oauth20.oauth2tool import getRequest

from dateutil import parser
from dateutil import tz


class Provider():
    def __init__(self, ctx, source):
        self._ctx = ctx
        self._source = source

    # Currently only vCardOOo supports multiple address books
    def supportAddressBook(self):
        return False

    # Currently only vCardOOo does not supports group
    def supportGroup(self):
        return True

    def parseDateTime(self, timestamp):
        datetime = uno.createUnoStruct('com.sun.star.util.DateTime')
        try:
            dt = parser.parse(timestamp)
        except parser.ParserError:
            pass
        else:
            datetime.Year = dt.year
            datetime.Month = dt.month
            datetime.Day = dt.day
            datetime.Hours = dt.hour
            datetime.Minutes = dt.minute
            datetime.Seconds = dt.second
            datetime.NanoSeconds = dt.microsecond * 1000
            datetime.IsUTC = dt.tzinfo == tz.tzutc()
        return datetime

    # Method called from User.__init__()
    # This main method call Request with OAuth2 mode
    def getRequest(self, url, name):
        return getRequest(self._ctx, url, name)

    # Method called from User.__init__()
    def insertUser(self, database, request, scheme, server, name, pwd):
        userid = self.getNewUserId(request, scheme, server, name, pwd)
        return database.insertUser(userid, scheme, server, '', name)

    # Need to be implemented method
    def getNewUserId(self, request, scheme, server, name, pwd):
        raise NotImplementedError

    # Method called from DataSource.getConnection()
    def initAddressbooks(self, database, user):
        books = self.getAddressbooks(database, user)
        self._initUserBooks(database, user, books)

    def getAddressbooks(self, database, user):
        raise NotImplementedError

    def _initUserBooks(self, database, user, books):
        count = 0
        modified = False
        for uri, name, tag, token in books:
            if user.hasBook(uri):
                book = user.getBook(uri)
                if book.isRenamed(name):
                    database.updateAddressbookName(book.Id, name)
                    book.setName(name)
                    modified = True
            else:
                args = database.insertBook(user.Id, uri, name, tag, token)
                book = user.setNewBook(uri, **args)
                modified = True
            self.initUserGroups(database, user, book)
            count += 1
        if not count:
            raise getSqlException(self._ctx, self._source, 10008, 70201, user.Name, user.Server)
        if modified and self.supportAddressBook():
            database.initAddressbooks(user)

    def initUserGroups(self, database, user, book):
        groups = self.getUserGroups(database, user, book)
        self._initUserGroup(database, user, book, groups)

    def _initUserGroup(self, database, user, book, groups):
        for uri, name in groups:
            if book.hasGroup(uri):
                group = book.getGroup(uri)
                if group.isRenamed(name):
                    database.updateGroupName(book.Id, group.Id, name)
                    database.renameGroupView(name, group.Name)
                    group.setName(name)
            else:
                args = database.insertGroup(book.Id, uri, name)
                group = book.setNewGroup(uri, *args)
                database.createGroupView(user, group)

    def firstPullCard(self, database, user, book, pages, count):
        raise NotImplementedError

    def pullCard(self, database, user, book, pages, count):
        raise NotImplementedError

    def parseCard(self, database, logger=None):
        raise NotImplementedError

    def raiseForStatus(self, resource, response, user):
        name = response.Parameter.Name
        url = response.Parameter.Url
        status = response.StatusCode
        msg = response.Text
        response.close()
        raise getSqlException(self._ctx, self._source, 10008, resource, name, status, user, url, msg)

    def getLoggerArgs(self, response, mtd, parameter, user):
        status = response.StatusCode
        msg = response.Text
        response.close()
        return ['Provider', mtd, 70101, parameter.Name, status, user, parameter.Url, msg]

    # Can be overwritten method
    def syncGroups(self, _database, _user, _book, pages, count):
        return pages, count, None
