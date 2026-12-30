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

g_protocol = 'juda:hsqldb:'
g_folder = 'hsqldb'
g_jar = 'hsqldb.jar'
g_class = 'org.hsqldb.jdbcDriver'
g_version = '2.7.4'

g_catalog = 'PUBLIC'
g_schema = 'PUBLIC'
g_role = 'FrontOffice'
g_dotcode = 183

# XXX: If we want to be able to create DataBase we need to get some
# XXX: DriverPropertyInfo from the driver. Here is the necessary information
g_drvinfos = {'AutoIncrementCreation':   lambda x: x.Value,     # noqa
              'RowVersionCreation':      lambda x: x.Choices,   # noqa
              'TypeInfoSettings':        lambda x: x.Choices,   # noqa
              'TablePrivilegesSettings': lambda x: x.Choices}   # noqa
