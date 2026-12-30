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

from .dialog.editormanager import EditorManager

from ..unotool.jobasync import JobAsync


class EditorJob(JobAsync):
    _validators = {}

    def _getManagerKey(self, kwargs):
        return kwargs.get('url', None)

    def _createManager(self, ctx, **kwargs):
        validator = kwargs.pop('validator', None)
        if validator:
            kwargs['validator'] = self.popArguments(validator)
        metadata = kwargs.pop('metadata', None)
        if metadata:
            kwargs['metadata'] = self.popArguments(metadata)
        return EditorManager(ctx, self, **kwargs)
