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

from com.sun.star.frame import XDispatchProvider

from com.sun.star.lang import XInitialization
from com.sun.star.lang import XServiceInfo

from gdrive.dispatch import Dispatch

from gdrive.unotool.helper import hasFrameInterface

from gdrive.configuration import g_scheme

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.gDriveOOo.Dispatcher'
g_ServiceNames = ('io.github.prrvchr.gDriveOOo.Dispatcher', )


class Dispatcher(unohelper.Base,
                 XDispatchProvider,
                 XInitialization,
                 XServiceInfo):
    def __init__(self, ctx):
        self._ctx = ctx
        self._frame = None
        self._protocol = '%s:' % g_scheme

# XInitialization
    def initialize(self, args):
        if isinstance(args, tuple) and len(args) and hasFrameInterface(args[0]):
            self._frame = args[0]

# XDispatchProvider
    def queryDispatch(self, url, _frame, _flags):
        dispatch = None
        if url.Protocol == self._protocol:
            dispatch = Dispatch(self._ctx, self._frame)
        return dispatch

    def queryDispatches(self, requests):
        dispatches = []
        for request in requests:
            dispatch = self.queryDispatch(request.FeatureURL, request.FrameName, request.SearchFlags)
            dispatches.append(dispatch)
        return tuple(dispatches)

    # XServiceInfo
    def supportsService(self, service):
        return g_ImplementationHelper.supportsService(g_ImplementationName, service)

    def getImplementationName(self):
        return g_ImplementationName

    def getSupportedServiceNames(self):
        return g_ImplementationHelper.getSupportedServiceNames(g_ImplementationName)


g_ImplementationHelper.addImplementation(Dispatcher,                      # UNO object class
                                         g_ImplementationName,            # Implementation name
                                         g_ServiceNames)                  # List of implemented services
