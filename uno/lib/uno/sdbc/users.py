#!
# -*- coding: utf_8 -*-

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

import uno
import unohelper

from com.sun.star.beans.PropertyAttribute import BOUND
from com.sun.star.beans.PropertyAttribute import READONLY

from com.sun.star.container import XEnumerationAccess
from com.sun.star.container import XIndexAccess
from com.sun.star.container import XNameAccess

from com.sun.star.sdbcx import XGroupsSupplier
from com.sun.star.sdbcx import XUser

from com.sun.star.uno import XAdapter

from ..dbqueries import getSqlQuery

from ..dbtool import getKeyMapSequenceFromResult
from ..dbtool import getSequenceFromResult

from ..unolib import PropertySet

from ..unotool import getProperty

import traceback


class Users(unohelper.Base,
            XAdapter,
            XEnumerationAccess,
            XIndexAccess,
            XNameAccess):

    def __init__(self, ctx, connection):
        print("DataContainer.__init__() 1")
        query = getSqlQuery(ctx, 'getUsers')
        result = connection.createStatement().executeQuery(query)
        users = getSequenceFromResult(result)
        #query = getSqlQuery(self._ctx, 'getPrivileges')
        #result = self._connection.createStatement().executeQuery(query)
        #privileges = getKeyMapSequenceFromResult(result)
        self._elements = {user: User(ctx, connection, user) for user in users}
        self._typename = 'string'
        print("DataContainer.__init__() 2")

    # XAdapter
    def queryAdapted(self):
        print("DataContainer.queryAdapter()")
        return self
    def addReference(self, reference):
        pass
    def removeReference(self, reference):
        pass

    # XElementAccess <- XEnumerationAccess / XIndexAccess / XNameAccess
    def getElementType(self):
        print("DataContainer.getElementType()")
        return uno.getTypeByName(self._typename)
    def hasElements(self):
        print("DataContainer.hasElements()")
        return len(self._elements) != 0

    # XEnumerationAccess
    def createEnumeration(self):
        print("DataContainer.createEnumeration()")

    # XIndexAccess
    def getCount(self):
        print("DataContainer.getCount()")
        return len(self._elements)
    def getByIndex(self, index):
        print("DataContainer.getByIndex() %s" % index)
        return None

    # XNameAccess
    def getByName(self, name):
        print("DataContainer.getByName() %s" % name)
        return self._elements[name]
    def getElementNames(self):
        elements = tuple(self._elements.keys())
        print("DataContainer.getElementNames() %s" % (elements, ))
        return elements
    def hasByName(self, name):
        print("DataContainer.hasByName() %s" % name)
        return name in self._elements


class User(unohelper.Base,
           XAdapter,
           XGroupsSupplier,
           XUser,
           PropertySet):

    def __init__(self, ctx, connection, name):
        self._ctx = ctx
        self._connection = connection
        self.Name = name
        print("DataBaseUser.__init__() %s" % name)

# XAdapter
    def queryAdapted(self):
        print("DataBaseUser.queryAdapted()")
        return self
    def addReference(self, reference):
        pass
    def removeReference(self, reference):
        pass

# XAuthorizable <- XUser
    def getPrivileges(self, objname, objtype):
        print("DataBaseUser.getPrivileges() %s - %s" % (objname, objtype))
        pass
    def getGrantablePrivileges(self, objname, objtype):
        print("DataBaseUser.getGrantablePrivileges() %s - %s" % (objname, objtype))
        pass
    def grantPrivileges(self, objname, objtype, objprivilege):
        print("DataBaseUser.grantPrivileges() %s - %s - %s" % (objname, objtype, objprivilege))
        pass
    def revokePrivileges(self, objname, objtype, objprivilege):
        print("DataBaseUser.revokePrivileges() %s - %s - %s" % (objname, objtype, objprivilege))
        pass

# XGroupsSupplier
    def getGroups(self):
        print("DataBaseUser.getGroups()")
        return None

# XUser
    def changePassword(self, oldpwd, newpwd):
        print("DataBaseUser.changePassword()")
        query = getSqlQuery(self._ctx, 'changePassword', newpwd)
        print("DataBaseUser.changePassword() %s" % query)
        result = self._connection.createStatement().executeUpdate(query)
        print("DataBaseUser.changePassword() %s" % result)

# XPropertySet
    def _getPropertySetInfo(self):
        properties = {}
        properties['Name'] = getProperty('Name', 'string', READONLY)
        return properties
