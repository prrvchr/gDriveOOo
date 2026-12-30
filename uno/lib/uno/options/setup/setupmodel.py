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

from ...unotool.helper import canUpdatePackages
from ...unotool.helper import getStringResource

from ...config.configuration import g_dialog

from ...configuration import g_extension
from ...configuration import g_identifier


class SetupModel():
    def __init__(self, ctx, config):
        self._config = config
        self._update = canUpdatePackages()
        self._resolver = getStringResource(ctx, g_identifier, g_dialog, 'SetupOption')
        self._resources = {'Title': 'SetupOption.FixedLine1.Label'}

    @property
    def _setup(self):
        return self._config.getByHierarchicalName('Setup/Update')

    @_setup.setter
    def _setup(self, setup):
        self._config.getByName('Setup').replaceByName('Update', setup)

# OptionsModel getter methods
    def getViewData(self):
        return self._getTitle()

    def getInitData(self):
        return self._setup, self._update

# OptionsModel setter methods
    def saveSetting(self, setup):
        if self._update and setup != self._setup:
            self._setup = setup
            return True
        return False

# OptionsModel private getter methods
    def _getTitle(self):
        resource = self._resources.get('Title')
        return self._resolver.resolveString(resource).format(extension=g_extension)
