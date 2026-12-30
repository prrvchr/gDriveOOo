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

# jdbcDriverOOo general configuration
g_extension = 'jdbcDriverOOo'
g_identifier = f'io.github.prrvchr.{g_extension}'
g_services = ('io.github.prrvchr.jdbcdriver.sdbc.Driver',
              'io.github.prrvchr.jdbcdriver.sdbcx.Driver',
              'io.github.prrvchr.jdbcdriver.sdb.Driver')
g_service = f'{g_identifier}.Driver'
g_drivers = f'{g_identifier}.Drivers'
g_apilevel = {0: 'com.sun.star.sdbc',
              1: 'com.sun.star.sdbcx',
              2: 'com.sun.star.sdb'}

g_agent = 'SupportsInstrumentationAgent'
g_url = 'juda:'
g_protocol = g_url + 'jdbc'
g_java = '17'
g_script = 'JavaInfo.io.github.prrvchr.java.info.JavaInfo.getVersion'

# jdbcDriverOOo special configuration
g_basename = 'Driver'
g_defaultlog = f'{g_identifier}.Driver'
g_errorlog = f'{g_identifier}.Error'

g_version = '1.7.1'
