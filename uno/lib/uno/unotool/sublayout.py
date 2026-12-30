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

from com.sun.star.awt.PosSize import POSSIZE

from com.sun.star.awt import WindowEvent

from com.sun.star.awt import XWindowListener


class SubLayout(unohelper.Base,
                XWindowListener):
    """Composite layout manager enabling recursive nesting and deferred loading of sub-layouts.

    Wraps a primary `Layout` (or another `SubLayout`) and propagates size deltas from the
    host window down to dynamically registered child layouts. Exposes the same `.window`
    and `.size` interface as `Layout` for seamless polymorphism.

    Args:
        layout (Layout | SubLayout): The root layout instance managed at this level.
    """
    def __init__(self, layout):
        self._layout = layout
        self._subs = []

    @property
    def window(self):
        """XWindow: The underlying UNO container window of the root layout."""
        return self._layout.window

    @property
    def size(self):
        """Rectangle: The factory dimensions of the root layout."""
        return self._layout.size

    @property
    def isDisposed(self):
        return self._layout.isDisposed

    def addLayout(self, layout):
        """Registers a child layout and immediately synchronizes it with current window deltas.

        Supports deferred instantiation: if the host window was already resized prior to
        registration, the child layout automatically catches up to the current dimensions.

        Args:
            layout (Layout | SubLayout): The child layout instance to attach.

        Returns:
            SubLayout: Returns `self` to enable method chaining.
        """
        if self._layout.isDisposed:
            return
        if layout not in self._subs:
            self._subs.append(layout)
            self._resize()
        return self

    def updateControl(self, control):
        self._layout.updateControl(control)

    def dispose(self):
        if self._layout.isDisposed:
            return
        if self._layout.window:
            self._layout.window.removeWindowListener(self)
        for layout in self._subs:
            layout.dispose()
        self._subs.clear()
        self._layout.dispose()

    def windowResized(self, event):
        """Propagates resize events to the root layout and cascades size deltas to all children.

        Args:
            event (WindowEvent): The UNO window resize event.
        """
        if self._layout.isDisposed:
            return
        self._layout.windowResized(event)
        self._resize()

    def _resize(self):
        possize = self.window.getPosSize()
        width = possize.Width - self.size.Width
        height = possize.Height - self.size.Height

        for layout in self._subs:
            size = layout.size
            layout.window.setPosSize(0, 0, size.Width + width, size.Height + height, POSSIZE)
            event = WindowEvent()
            event.Source = layout.window
            layout.windowResized(event)

    def windowMoved(self, event):
        pass

    def windowShown(self, event):
        pass

    def windowHidden(self, event):
        pass

    def disposing(self, event):
        pass
