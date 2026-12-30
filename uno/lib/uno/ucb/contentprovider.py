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

from com.sun.star.logging.LogLevel import INFO
from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.lang import XServiceInfo

from com.sun.star.uno import Exception as UnoException

from com.sun.star.ucb import XContentIdentifierFactory
from com.sun.star.ucb import XContentProvider
from com.sun.star.ucb import IllegalIdentifierException

from .ucp.identifier import Identifier

from .datasource import DataSource

from .unotool.helper import getUrlTransformer

from .helper import getPresentationUrl

import traceback


class ContentProvider(unohelper.Base,
                      XServiceInfo,
                      XContentIdentifierFactory,
                      XContentProvider):
    def __init__(self, ctx, logger, implementation, authority, arguments):
        self._ctx = ctx
        self._implementation = implementation
        self._authority = authority
        self._services = ('com.sun.star.ucb.ContentProvider', implementation)
        self._transformer = getUrlTransformer(ctx)
        self._logger = logger
        self._logger.logr(INFO, 30101, arguments)

    __datasource = None

    @property
    def _datasource(self):
        if ContentProvider.__datasource is None:
            datasource = DataSource(self._ctx, self._logger)
            ContentProvider.__datasource = datasource
        return ContentProvider.__datasource

    # XContentIdentifierFactory
    def createContentIdentifier(self, url):
        identifier = Identifier(self._getPresentationUrl(url))
        self._logger.logr(INFO, 30201, url, identifier.getContentIdentifier())
        return identifier

    # XContentProvider
    def queryContent(self, identifier):
        try:
            content = None
            url = self._getPresentationUrl(identifier.getContentIdentifier())
            content = self._datasource.queryContent(self, self._authority, url)
            self._logger.logr(INFO, 30301, url)
            return content
        except IllegalIdentifierException as e:
            self._logger.logr(SEVERE, 30302, e.Message)
            raise e
        except UnoException as e:
            self._logger.logr(SEVERE, 30303, type(e).__name__, e.Message)
            raise IllegalIdentifierException(e.Message, e.Context)
        except Exception as e:
            msg = self._logger.resolveString(30304, type(e).__name__, traceback.format_exc())
            self._logger.logrp(SEVERE, 30300, msg)
            raise IllegalIdentifierException(msg, self)

    def compareContentIds(self, id1, id2):
        uri1 = self._datasource.parseUrl(self._getPresentationUrl(id1.getContentIdentifier()))
        uri2 = self._datasource.parseUrl(self._getPresentationUrl(id2.getContentIdentifier()))
        auth1 = uri1.getAuthority() if uri1.hasAuthority() else self._datasource.getDefaultUser()
        auth2 = uri2.getAuthority() if uri2.hasAuthority() else self._datasource.getDefaultUser()
        if (auth1 != auth2 or uri1.getPath() != uri2.getPath()):
            self._logger.logr(INFO, 30401, uri1.getUriReference(), uri2.getUriReference())
            compare = -1
        else:
            self._logger.logr(INFO, 30402, uri1.getUriReference(), uri2.getUriReference())
            compare = 0
        return compare

    # XServiceInfo
    def supportsService(self, service):
        return service in self._services

    def getImplementationName(self):
        return self._implementation

    def getSupportedServiceNames(self):
        return self._services

    # Private methods
    def _getPresentationUrl(self, url):
        return getPresentationUrl(self._transformer, url)
