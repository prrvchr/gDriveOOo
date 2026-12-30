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

from .editorjob import EditorJob

from ..unotool.helper import executeDesktopDispatch

from ..config.configuration import g_editor
from ..config.configuration import g_jobservice


def showEditor(ctx, listener=None, /, validator=None, metadata=None, **kwargs):  # noqa
    if validator is not None:
        kwargs['Validator'] = EditorJob.registerArguments(validator)
    if metadata is not None:
        kwargs['Metadata'] = EditorJob.registerArguments(metadata)
    url = g_jobservice + g_editor
    executeDesktopDispatch(ctx, url, listener, **kwargs)
