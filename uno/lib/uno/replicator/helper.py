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

from .replicatorjob import ReplicatorJob

from ..unotool.helper import executeDesktopDispatch

from ..config.configuration import g_jobservice
from ..config.configuration import g_replicator


def startReplicator(ctx, listener=None, /, users=None, **kwargs):  # noqa
    if users is not None:
        kwargs['Users'] = ReplicatorJob.registerArguments(users)
    url = g_jobservice + g_replicator
    executeDesktopDispatch(ctx, url, listener, **kwargs)
