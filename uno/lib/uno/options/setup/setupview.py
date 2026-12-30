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


class SetupView():
    def __init__(self, ctx, window, handler, title):
        self._window = getContainerWindow(ctx, window.getPeer(), handler, g_identifier, 'SetupOption')
        self._getTitle().Model.Label = title
        self._layout = Layout(self._window, **self._getLayouts())
        self._window.setVisible(True)

# OptionsView getter methods
    def getLayout(self):
        return self._layout

    def getViewData(self):
        return self.getSetupMode()

    def getSetupMode(self):
        return self._getSetupMode().getSelectedItemPos()

# OptionView setter methods
    def dispose(self):
        if self._layout:
            self._layout.dispose()
            self._layout = None
        if self._window:
            self._window.dispose()
            self._window = None

    def initView(self, setup, update):
        self._setSetup(setup, update)

# OptionsView private setter methods
    def _getLayouts(self):
        return {'horizontals': self._getHorizontals(),
                'tops': self._getTops()}

    def _getHorizontals(self):
        yield self._getTitle()
        yield self._getSetupMode()

    def _getTops(self):
        yield self._getEditor()
        yield self._getSetup()

    def _setSetup(self, setup, update):
        if update:
            control = self._getSetupMode()
            control.Model.Enabled = True
            control.selectItemPos(setup, True)

# OptionsView private control methods
    def _getTitle(self):
        return self._window.getControl('FixedLine1')

    def _getSetupMode(self):
        return self._window.getControl('ListBox1')

    def _getEditor(self):
        return self._window.getControl('CommandButton1')

    def _getSetup(self):
        return self._window.getControl('CommandButton2')
