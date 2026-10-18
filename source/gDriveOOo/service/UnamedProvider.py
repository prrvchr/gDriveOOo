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

from com.sun.star.lang import XServiceInfo

from com.sun.star.ucb import XContentProvider
from com.sun.star.ucb import XContentProviderSupplier
from com.sun.star.ucb import XContentIdentifierFactory

from com.sun.star.logging.LogLevel import INFO

from gdrive.contentprovider import ContentProvider

from gdrive.logger.helper import getLogger

from gdrive.configuration import g_basename
from gdrive.configuration import g_defaultlog

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.gDriveOOo.UnamedProvider'
g_ServiceNames = ('io.github.prrvchr.gDriveOOo.UnamedProvider',
                  'com.sun.star.ucb.ContentProviderProxy')


class UnamedProvider(unohelper.Base,
                     XServiceInfo,
                     XContentProvider,
                     XContentProviderSupplier,
                     XContentIdentifierFactory):
    def __init__(self, ctx):
        self._ctx = ctx
        self._provider = None
        self._logger = getLogger(ctx, g_defaultlog, g_basename)
        self._logger.logr(INFO, 20101, g_ImplementationName)

    # XContentProvider
    def queryContent(self, identifier):
        return self.getContentProvider().queryContent(identifier)

    def compareContentIds(self, identifier1, identifier2):
        return self.getContentProvider().compareContentIds(identifier1, identifier2)

    # XContentIdentifierFactory
    def createContentIdentifier(self, identifier):
        return self.getContentProvider().createContentIdentifier(identifier)

    # XContentProviderSupplier
    def getContentProvider(self):
        if self._provider is None:
            self._provider = ContentProvider(self._ctx, self._logger, g_ImplementationName, False, 'Unamed')
        return self._provider

    # XParameterizedContentProvider
    def registerInstance(self, _template, _arguments, _replace):
        return None

    def deregisterInstance(self, scheme, authority):
        pass

    # XServiceInfo
    def supportsService(self, service):
        return g_ImplementationHelper.supportsService(g_ImplementationName, service)

    def getImplementationName(self):
        return g_ImplementationName

    def getSupportedServiceNames(self):
        return g_ImplementationHelper.getSupportedServiceNames(g_ImplementationName)


g_ImplementationHelper.addImplementation(UnamedProvider,                  # UNO object class
                                         g_ImplementationName,            # Implementation name
                                         g_ServiceNames)                  # List of implemented services
