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

from ..configuration import g_extension
from ..configuration import g_identifier


g_sep = '/'
g_offset = 11
g_dialog = 'dialogs'
g_resource = 'resource'
g_requirements = 'requirements.txt'
g_jobservice = 'vnd.sun.star.job:service='

# Controller Job name
g_ctrljob = g_extension + '.Controller'

# Setup Job name
g_setupjob = g_extension + '.Setup'

# Setup service name
g_setup = g_identifier + '.Setup'

# Logger service name
g_logger = g_identifier + '.Logger'

# Editor service name
g_editor = g_identifier + '.Editor'

# RollerHandler service name
g_roller = g_identifier + '.RollerHandler'

# Replicator service name
g_replicator = g_identifier + '.Replicator'


class State:
    OK = 0
    FALLBACK = 9
    RESTART = 14
    fallback = False
    restart = False
