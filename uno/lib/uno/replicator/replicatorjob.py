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

from .dialog.replicatormanager import ReplicatorManager

from ..unotool.jobasync import JobAsync


class ReplicatorJob(JobAsync):
    def _createManager(self, ctx, **kwargs):
        token = kwargs.pop('users', None)
        if token:
            kwargs['users'] = self.popArguments(token)
        return ReplicatorManager(ctx, self, **kwargs)
