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

from com.sun.star.logging.LogLevel import ALL

from .loggerpool import LoggerPool

from ..unotool.helper import getResourceLocation
from ..unotool.helper import getStringResourceWithLocation

from ..config.configuration import g_resource

from ..configuration import g_basename
from ..configuration import g_extension
from ..configuration import g_identifier


# XXX: This LogWrapper allows using variable number of argument in Python
# XXX: while the UNO Logging API does not allow it
class LogWrapper():
    def __init__(self, ctx, name=None, basename=None, logger=None):
        self._ctx = ctx
        basename = basename or g_basename
        url, log = self._getPoolLogger(ctx, name, basename, logger)
        self._basename = basename
        self._logger = log
        self._level = ALL
        self._url = url

    # XLogger
    @property
    def Name(self):
        return self._logger.Name

    @property
    def Level(self):
        return self._logger.Level

    @Level.setter
    def Level(self, value):
        self._logger.Level = value

    @property
    def Logger(self):
        return self._logger.Logger

    # Public getter method
    def isLoggable(self, level):
        return self._logger.isLoggable(level)

    def resolveString(self, resource, /, *args):  # noqa
        if self._logger.hasEntryForId(resource):
            return self._logger.resolveString(resource, args)
        else:
            return self._getErrorMessage(resource)

    # Public setter method
    def addLogHandler(self, handler):
        self._logger.addLogHandler(handler)

    def removeLogHandler(self, handler):
        self._logger.removeLogHandler(handler)

    def addModifyListener(self, listener):
        self._logger.addModifyListener(listener)

    def removeModifyListener(self, listener):
        self._logger.removeModifyListener(listener)

    def log(self, level, message):
        self._logger.log(level, message)

    def logp(self, level, clazz, method, message):
        self._logger.logp(level, clazz, method, message)

    def logrb(self, level, resource, /, *args):  # noqa
        if self._logger.hasEntryForId(resource):
            self._logger.logrb(level, resource, args)
        else:
            self._logger.log(level, self._getErrorMessage(resource))

    def logprb(self, level, clazz, method, resource, /, *args):  # noqa
        if self._logger.hasEntryForId(resource):
            self._logger.logprb(level, clazz, method, resource, args)
        else:
            self._logger.logp(level, clazz, method, self._getErrorMessage(resource))

    # Pure Python method
    def logr(self, level, resource, /, *args):  # noqa
        cls = self._getResourceName(resource, 10000)
        method = self._getResourceName(resource, 100)
        self.logprb(level, cls, method, resource, *args)

    def logrp(self, level, resource, message):
        clazz = self._getResourceName(resource, 10000)
        method = self._getResourceName(resource, 100)
        self.logp(level, clazz, method, message)

    # Private getter method
    def _getResourceName(self, resource, factor):
        code = (resource // factor) * factor
        if self._logger.hasEntryForId(code):
            return self._logger.resolveString(code, ())
        return ''

    def _getErrorMessage(self, resource):
        resolver = getStringResourceWithLocation(self._ctx, self._url, 'Logger')
        return self._resolveErrorMessage(resolver, resource)

    def _resolveErrorMessage(self, resolver, resource):
        return resolver.resolveString(10101).format(resource, g_extension, g_resource, self._basename)

    def _getPoolLogger(self, ctx, name, basename, logger):
        url = getResourceLocation(ctx, g_identifier, g_resource)
        if logger:
            log = LoggerPool(ctx).getLocalizedLoggerFromLogger(logger, url, basename)
        else:
            log = LoggerPool(ctx).getLocalizedLogger(name, url, basename)
        return url, log
