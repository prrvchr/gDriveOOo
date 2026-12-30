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

from com.sun.star.task import XInteractionRequest
from com.sun.star.task import XInteractionAbort

from com.sun.star.auth import XInteractionUserName  # noqa
from com.sun.star.auth import OAuth2Request         # noqa

from .configuration import g_token


# Wrapper to make callable OAuth2Service
class NoOAuth2(object):
    def __call__(self, request):
        return request


# Wrapper to make callable OAuth2Service
class OAuth2OOo(NoOAuth2):
    def __init__(self, oauth2):
        self._oauth2 = oauth2

    def __call__(self, request):
        request.headers['Authorization'] = self._oauth2.getToken(g_token)
        return request


class InteractionAbort(unohelper.Base,
                       XInteractionAbort):

    # XInteractionAbort
    def select(self):
        pass


class InteractionUserName(unohelper.Base,
                          XInteractionUserName):
    def __init__(self):
        self._username = ''
        self._token = ''

    # XInteractionUserName
    def setUserName(self, name):
        self._username = name

    def getUserName(self):
        return self._username

    def setToken(self, token):
        self._token = token

    def getToken(self):
        return self._token

    def select(self):
        pass


class InteractionRequest(unohelper.Base,
                         XInteractionRequest):
    def __init__(self, source, url, user, options, message):
        self._request = self._getRequest(source, url, user, options, message)
        self._abort = InteractionAbort()
        self._continue = InteractionUserName()

    # XInteractionRequest
    def getRequest(self):
        return self._request

    def getContinuations(self):
        return (self._abort, self._continue)

    def _getRequest(self, context, url, user, options, message):
        request = OAuth2Request()
        classification = 'com.sun.star.task.InteractionClassification'
        request.Classification = uno.Enum(classification, 'QUERY')
        request.Context = context
        request.ResourceUrl = url
        request.UserName = user
        request.Format = options
        request.Message = message
        return request


class CustomParser():
    def __init__(self, keys, items, triggers, collectors):
        self._keys = keys
        self._items = items
        self._triggers = triggers
        self._collectors = collectors
        self._key = None
        self._values = None

    def hasItems(self):
        return any((self._items, self._triggers))

    def parse(self, results, prefix, event, value):
        if (prefix, event) in self._items:
            if self._values is None:
                item = self._items[(prefix, event)]
                results[item] = value
                if self._key == (prefix, event):
                    del self._items[(prefix, event)]
                    self._key = None
            else:
                self._values.append(value)
        elif (prefix, event, value) in self._triggers:
            item = self._triggers[(prefix, event, value)]
            key = self._keys[item]
            self._items[key] = item
            del self._triggers[(prefix, event, value)]
            if item in self._collectors:
                self._values = []
            else:
                self._key = key
        elif (prefix, event, value) in self._collectors:
            item = self._collectors[(prefix, event, value)]
            results[item] = self._values
            del self._collectors[(prefix, event, value)]
            self._values = None
