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

from ..unotool.helper import getStringResource

from ..config.configuration import g_resource

from ..configuration import g_identifier


class Task():
    def __init__(self, ctx, resource, callback=None):
        self._resolver = getStringResource(ctx, g_identifier, g_resource, resource)
        self._resources = {}
        self._callback = callback
        self.total = 0
        self.delay = 1
        self.step = 0

    def isExtended(self, total):
        return self.total > total

    def skipSteps(self):
        return 0

    def stepGetSkipStep(self):
        pass

    def getStepFinalize(self):
        return None

    def callback(self, success=True, error=None):
        if self._callback:
            self._callback(success, error)

    def resolveString(self, resource, *args):
        if self._resolver.hasEntryForId(resource):
            try:
                return self._resolver.resolveString(resource).format(*args)
            except Exception:
                pass
        print("Task.resolveString() ERROR: resource: %s - args: %s" % (resource, args))
        return ''

    def getClass(self, resource):
        return self.resolveString(self._getResource(resource, 10000))

    def getMethod(self, resource):
        return self.resolveString(self._getResource(resource, 100))

    def getMessage(self, code, *args):
        if code in self._resources:
            resource = self._resources.get(code)
            if resource.formatter:
                args = resource.formatter(self)
            return self._resolver.resolveString(resource.id).format(*args)
        return ''

    def _getStepSkipStep(self, code, *args):
        return code, args, self.stepGetSkipStep

    def _getResource(self, resource, factor):
        return (resource // factor) * factor
