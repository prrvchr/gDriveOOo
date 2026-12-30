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

from .setup import Setup

from ...unotool.resource import Resource

from .helper import checkAgent
from .helper import getJavaStatus
from .helper import getJavaVersion


class Java(Setup):
    def __init__(self, ctx, callback, state, java, agent=None):
        super().__init__(ctx, callback, state)
        self._code = 6
        self._minimum = ''
        self._version = ''
        self.total = 1
        self._resources = {1: Resource(20101), 2: Resource(20102)}
        self.steps = self._getSetupSteps(ctx, java, agent)

    def getHeader(self, **kwargs):
        return self._resolver.resolveString(20201).format(**kwargs)

    def setReport(self, reports, success):
        if not success:
            reports.append(self._getReport())
        return self._getHeader(), self._getResult()

    def callback(self, success=True, error=None):
        self._state.jcode = self._code
        self._callback(self._getSuccess(success), error)

    def stepCheckJavaStatus(self, ctx, version):
        self._minimum = version
        self._code = getJavaStatus(ctx)

    def stepCheckJavaVersion(self, ctx, extension, version, script):
        self._code, self._version = getJavaVersion(ctx, extension, version, script, True)

    def stepCheckJavaAgent(self, ctx, service, url, agent):
        self._code = checkAgent(ctx, service, url, agent)

    def _getSetupSteps(self, ctx, java, agent):
        yield self._getStepCheckJavaStatus(ctx, *java)
        if self._hasJava():
            self.total += 1
            yield self._getStepCheckJavaVersion(ctx, *java)
            if self._hasJava() and agent:
                self.total += 1
                yield self._getStepCheckJavaAgent(ctx, *agent)

    def _getStepCheckJavaStatus(self, ctx, _extension, version, _script):
        return 20301, (), self.stepCheckJavaStatus, ctx, version

    def _getStepCheckJavaVersion(self, ctx, extension, version, script):
        return 20401, (version, ), self.stepCheckJavaVersion, ctx, extension, version, script

    def _getStepCheckJavaAgent(self, ctx, service, url, agent):
        return 20501, (), self.stepCheckJavaAgent, ctx, service, url, agent

    def _hasJava(self):
        return self._code == 0

    def _noAgent(self):
        return self._code == 1

    def _getHeader(self):
        code = 20601 + self._code
        return self._resolver.resolveString(code).format(version=self._version, minimum=self._minimum)

    def _getReport(self):
        code = 20701 if self._noAgent() else 20702
        return self._resolver.resolveString(code), self._getResult(), False

    def _getResult(self):
        if self._hasJava():
            return 'Java JDK version %s' % self._version
        if self._noAgent():
            return ''
        return 'Java JDK version %s minimum' % self._minimum

    def _getSuccess(self, success):
        return success and self._hasJava()
