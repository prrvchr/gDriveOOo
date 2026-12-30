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

from ...unotool.sublayout import SubLayout

from ...unotool.helper import getContainerWindow

from ...configuration import g_identifier


class OptionView():
    def __init__(self, ctx, window, handler):
        self._window = getContainerWindow(ctx, window.getPeer(), handler, g_identifier, 'OptionDialog')
        self._layout = SubLayout(Layout(self._window, **self._getLayouts()))
        self._window.setVisible(True)

# OptionsView getter methods
    def getLayout(self):
        return self._layout

    def getFrame(self):
        return self._getFrame()

# OptionView setter methods
    def dispose(self):
        if self._layout:
            self._layout.dispose()
            self._layout = None
        if self._window:
            self._window.dispose()
            self._window = None

    def initView(self, level, crs, system, rst, enabled, state):
        self._getApiLevel(level).State = 1
        self._getCachedRowSet().State = int(crs)
        self._getSytemTable().State = int(system)
        self.refreshView(rst, enabled, state)

    def refreshView(self, rst, enabled, state):
        if state.java:
            self._getResultSetType(rst).State = 1
        else:
            self._getResultSetType(0).State = 1
        self.enableResultSetType(state.java and enabled)
        self.enableCachedRowSet(state.java and enabled and rst != 0)

    def enableResultSetType(self, enabled, options=(0, 1, 2)):
        for index in options:
            self._getResultSetType(index).Model.Enabled = enabled

    def enableCachedRowSet(self, enabled):
        self._getCachedRowSet().Model.Enabled = enabled

    def _getLayouts(self):
        return {'horizontals': self._getHorizontals(),
                'rows': self._getRows(),
                'tops': self._getTops()}

    def _getHorizontals(self):
        yield self._getFrame()
        yield self._getFixedLine()

    def _getRows(self):
        yield self._getOptionButton(2), self._getOptionButton(3)
        yield self._getOptionButton(5), self._getOptionButton(6)

    def _getTops(self):
        yield self._getSytemTable()

# OptionView private control methods
    def _getFrame(self):
        return self._window.getControl('FrameControl1')

    def _getFixedLine(self):
        return self._window.getControl('FixedLine1')

    def _getOptionButton(self, index):
        return self._window.getControl(f'OptionButton{index}')

    def _getApiLevel(self, index):
        return self._window.getControl('OptionButton%s' % (index + 1))

    def _getResultSetType(self, index):
        return self._window.getControl('OptionButton%s' % (index + 4))

    def _getCachedRowSet(self):
        return self._window.getControl('CheckBox1')

    def _getSytemTable(self):
        return self._window.getControl('CheckBox2')
