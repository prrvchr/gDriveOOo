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
    def __init__(self, ctx, window, handler, title):
        self._window = getContainerWindow(ctx, window.getPeer(), handler, g_identifier, 'OptionDialog')
        self._getTitle().Model.Label = title
        self._layout = SubLayout(Layout(self._window, **self._getLayouts()))
        self._window.setVisible(True)

# OptionView getter methods
    def getLayout(self):
        return self._layout

    def getFrame(self):
        return self._getFrame()

    def getViewData(self):
        return int(self._getTimeout().Value), self._getViewName().Text

# OptionView setter methods
    def dispose(self):
        if self._layout:
            self._layout.dispose()
            self._layout = None

    def initView(self, timeout, view, state):
        self._getTimeout().Value = timeout
        self._getViewName().Text = view
        self.refreshView(state)

    def refreshView(self, state):
        self._getDatasource().Model.Enabled = state.database
        self._getViewName().Model.Enabled = not state.database

    def _getLayouts(self):
        return {'horizontals': self._getHorizontals(),
                'tops': self._getTops()}

    def _getHorizontals(self):
        yield self._getFrame()
        yield self._getTitle()
        yield self._getViewName()

    def _getTops(self):
        yield self._getTimeout()
        yield self._getDatasource()

# OptionView private control methods
    def _getFrame(self):
        return self._window.getControl('FrameControl1')

    def _getTitle(self):
        return self._window.getControl('FixedLine1')

    def _getTimeout(self):
        return self._window.getControl('NumericField1')

    def _getDatasource(self):
        return self._window.getControl('CommandButton1')

    def _getViewLabel(self):
        return self._window.getControl('Label3')

    def _getViewName(self):
        return self._window.getControl('TextField1')
