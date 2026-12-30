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

from threading import RLock


class Users:
    _users = {}
    _lock = RLock()

    def hasUser(self, name):
        with Users._lock:
            return name in Users._users

    def getUser(self, name):
        with Users._lock:
            return Users._users.get(name)

    def drainEvents(self, ctx):
        pass

    def addUser(self, user):
        with Users._lock:
            Users._users[user.Name] = user
            return user

    def removeUser(self, name):
        with Users._lock:
            user = Users._users.pop(name, None)
        if user is not None:
            user.dispose()

    def getUsers(self):
        with Users._lock:
            return list(Users._users.values())

    def hasSession(self):
        with Users._lock:
            return any(user.hasSession() for user in Users._users.values())

    def countSession(self):
        with Users._lock:
            return sum(1 for user in Users._users.values() if user.hasSession())

    def __len__(self):
        with Users._lock:
            return len(Users._users)

    def dispose(self):
        with Users._lock:
            users = list(Users._users.values())
            Users._users.clear()
        for user in users:
            user.dispose()
