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

from gdrive.replicator.replicatorjob import ReplicatorJob

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.gDriveOOo.Replicator'
g_ServiceNames = ('io.github.prrvchr.gDriveOOo.Replicator',
                  'com.sun.star.task.Job')


class Replicator(ReplicatorJob):
    _implementation = g_ImplementationName
    _services = g_ServiceNames


g_ImplementationHelper.addImplementation(Replicator,
                                         g_ImplementationName,
                                         g_ServiceNames)
