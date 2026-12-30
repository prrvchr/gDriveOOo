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


class OptionModel():
    def __init__(self, config, restart):
        self._java = False
        self._keys = ('ApiLevel', 'ResultSetType', 'ShowSystemTable', 'UseCachedRowSet')
        self._config = config
        self._settings = self._getSettings()
        restart.register('apilevel', self._settings.get('ApiLevel'))
        self._restart = restart

# OptionModel getter methods
    def getInitData(self, state):
        self._settings = self._getSettings()
        level = self._settings.get('ApiLevel')
        crs = self._settings.get('UseCachedRowSet')
        system = self._settings.get('ShowSystemTable')
        rst = self._settings.get('ResultSetType')
        enabled = self._isRowSetEnabled(level)
        self._java = state.java
        return level, crs, system, rst, enabled, state

    def getRefreshData(self, state):
        level = self._settings.get('ApiLevel')
        rst = self._settings.get('ResultSetType')
        enabled = self._isRowSetEnabled(level)
        self._java = state.java
        return rst, enabled, state

    def getConfigApiLevel(self):
        return self._config.getByName('ApiLevel')

# OptionModel setter methods
    def setApiLevel(self, level):
        self._settings['ApiLevel'] = level
        self._restart.update('apilevel', level)
        return self._java and self._isRowSetEnabled(level)

    def setResultSetType(self, level):
        self._settings['ResultSetType'] = level
        return level != 0

    def setCachedRowSet(self, state):
        self._settings['UseCachedRowSet'] = bool(state)

    def setSystemTable(self, state):
        self._settings['ShowSystemTable'] = bool(state)

    def saveSetting(self):
        for key in self._keys:
            if key != 'ResultSetType' or self._java:
                value = self._settings.get(key)
                if value != self._config.getByName(key):
                    self._config.replaceByName(key, value)
        if self._config.hasPendingChanges():
            self._config.commitChanges()
            return True
        return False

# OptionModel private methods
    def _getSettings(self):
        settings = {}
        for key in self._keys:
            settings[key] = self._config.getByName(key)
        return settings

    def _isRowSetEnabled(self, level):
        return level != 0
