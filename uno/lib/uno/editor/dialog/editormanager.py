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

from .editormodel import EditorModel

from .editorview import EditorView

from .editorhandler import CloseListener
from .editorhandler import WindowHandler

from ...unotool.jobmanager import JobManager

from ...unotool.helper import notifyDispatch


class EditorManager(JobManager):
    def __init__(self, ctx, job, /, url=None, parent=None, validator=None, callback=None, dispatch=None, **kwargs):  # noqa
        super().__init__(ctx)
        self._job = job
        self._dispatch = dispatch
        self._callback = callback
        self._model = EditorModel(ctx, url, validator, **kwargs)
        self._listener = CloseListener(self)
        self._view = EditorView(ctx, parent, WindowHandler(self), self._listener, *self._model.getViewData())
        self._view.setTextContent(*self._model.getFileContent())

# ManagerJob methods
    def wakeUp(self):
        self._view.toFront()

    def terminate(self, _desktop):
        self._close()

# XCloseListener
    def queryClosing(self, _source, _ownership):
        self._dispose()

    def notifyClosing(self, source):
        source.removeCloseListener(self._listener)
        self._view.dispose()

    def textChanged(self):
        msg, enabled = self._model.getMessage(self._view.getTextContent())
        self._view.setMessage(msg)
        self._view.enableSave(enabled)

    def cancel(self):
        self._close()

    def save(self):
        text = self._view.getTextContent()
        valid, msg, start, end = self._model.validate(text)
        if not valid:
            self._view.setMessage(msg)
            self._view.selectRange(start, end)
            self._view.enableSave(False)
            return
        self._model.saveContent(text)
        self._close()

    def _close(self):
        self._view.close()

    def _dispose(self):
        self._view.enableButtons(False)
        self._model.saveWindowPosSize(self._view.getWindowPosSize())
        if self._dispatch:
            notifyDispatch(self._job, self._dispatch)
        if self._job:
            self._job.removeManager(self._model.url)
