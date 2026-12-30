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

from ...unotool.layout import Layout

from ...unotool.helper import getContainerWindow

from ...configuration import g_identifier


class LogView():
    def __init__(self, ctx, window, handler):
        self._window = getContainerWindow(ctx, window.getPeer(), handler, g_identifier, 'LogOption')
        self._layout = Layout(self._window, **self._getLayouts())
        self._window.setVisible(True)

# LogView getter methods
    def getLayout(self):
        return self._layout

    def getLogger(self):
        return self._getLoggers().getSelectedItem()

    def getRollerHandler(self):
        return self._getRollerHandler().State

# LogView setter methods
    def dispose(self):
        if self._layout:
            self._layout.dispose()
            self._layout = None
        if self._window:
            self._window.dispose()
            self._window = None

    def initView(self, loggers):
        control = self._getLoggers()
        position = control.getSelectedItemPos()
        control.Model.StringItemList = loggers
        index = position if position != -1 else 0
        control.selectItemPos(index, True)
        self._getLogger().Model.Enabled = True

    def setLogger(self, logger):
        self._getLoggers().selectItem(logger, True)

    def updateLoggers(self, loggers):
        self._getLoggers().Model.StringItemList = loggers

    def setLogSetting(self, enabled, index, handler, roller):
        self._getLogger().State = int(enabled)
        self._setLogHandler(handler)
        self._getRollerHandler().State = int(roller)
        self.enableLogger(enabled, index)

    def enableLogger(self, enabled, index):
        self._enableLogLevel(enabled, index)
        self._getConsoleHandler().Model.Enabled = enabled
        control = self._getFileHandler()
        control.Model.Enabled = enabled
        isfile = enabled and control.State
        self.enableRoller(isfile)
        self.enableViewer(isfile)

    def enableRoller(self, enabled):
        self._getRollerHandler().Model.Enabled = enabled

    def enableViewer(self, enabled):
        self._getViewer().Model.Enabled = enabled

# LogView private methods
    def _getLayouts(self):
        return {'horizontals': self._getHorizontals(),
                'tops': self._getTops()}

    def _getHorizontals(self):
        yield self._getFixedLine()
        yield self._getLoggers()
        yield self._getLevel()

    def _getTops(self):
        yield self._getLogger()

    def _enableLogLevel(self, enabled, index):
        self._getLevelLabel().Model.Enabled = enabled
        control = self._getLevel()
        control.Model.Enabled = enabled
        position = index if enabled else control.getSelectedItemPos()
        if position != -1:
            control.selectItemPos(position, enabled)

    def _setLogHandler(self, handler):
        if handler:
            self._getFileHandler().State = 1
        else:
            self._getConsoleHandler().State = 1

# LogView private control methods
    def _getFixedLine(self):
        return self._window.getControl('FixedLine1')

    def _getLoggers(self):
        return self._window.getControl('ListBox1')

    def _getLogger(self):
        return self._window.getControl('CheckBox1')

    def _getRollerHandler(self):
        return self._window.getControl('CheckBox2')

    def _getLevelLabel(self):
        return self._window.getControl('Label2')

    def _getLevel(self):
        return self._window.getControl('ListBox2')

    def _getConsoleHandler(self):
        return self._window.getControl('OptionButton1')

    def _getFileHandler(self):
        return self._window.getControl('OptionButton2')

    def _getViewer(self):
        return self._window.getControl('CommandButton1')
