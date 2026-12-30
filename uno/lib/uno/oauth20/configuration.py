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

# OAuth2 configuration
g_extension = 'OAuth2OOo'
g_identifier = f'io.github.prrvchr.{g_extension}'
g_service = f'{g_identifier}.OAuth2Service'

g_chunk = g_chunk = 320 * 1024

g_token = 'Bearer ${AccessToken}'

g_wizard_page = 2  # -1 to disable
g_wizard_paths = ((1, 2, 3, 4), (1, 4))
g_refresh_overlap = 10  # must be positive, in second

g_basename = 'OAuth2'
g_defaultlog = f'{g_identifier}.Logger'
g_errorlog = f'{g_identifier}.Error'

g_version = '1.7.0'
