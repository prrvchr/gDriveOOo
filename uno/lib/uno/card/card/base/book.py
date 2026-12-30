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

from .group import Group

import json


class Book():
    def __init__(self, new, **kwargs):
        self._new = new
        self._id = kwargs.get('Book')
        self._uri = kwargs.get('Uri')
        self._name = kwargs.get('Name')
        self._tag = kwargs.get('Tag')
        self._token = kwargs.get('Token')
        groups = (Group(new, *group) for group in json.loads(kwargs.get('Groups', '[]')))
        self._groups = {group.Uri: group for group in groups}

    @property
    def Id(self):
        return self._id

    @property
    def Uri(self):
        return self._uri

    @property
    def Name(self):
        return self._name

    @property
    def Tag(self):
        return self._tag

    @property
    def Token(self):
        return self._token

    def isNew(self):
        return self._new

    def resetNew(self):
        self._new = False

    def hasGroup(self, uri):
        return uri in self._groups

    def getGroups(self):
        return self._groups.values()

    def getGroup(self, uri):
        return self._groups[uri]

    def setNewGroup(self, uri, *args):
        group = Group(True, *args)
        self._groups[uri] = group
        return group

    def isRenamed(self, name):
        return self._name != name

    def setName(self, name):
        self._name = name
