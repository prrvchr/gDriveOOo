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

from com.sun.star.document import XDocumentEventListener

from com.sun.star.frame import XTerminateListener

from com.sun.star.util import XCloseListener

from com.sun.star.util import CloseVetoException

from urllib.parse import unquote


class TerminateListener(unohelper.Base,
                        XTerminateListener):
    def __init__(self, datasource):
        self._datasource = datasource

    def queryTermination(self, event):
        pass

    def notifyTermination(self, _event):
        if self._datasource is not None:
            self._datasource.dispose()
            self._datasource = None

    def disposing(self, _event):
        self._datasource = None


class CloseListener(unohelper.Base,
                    XCloseListener):
    def __init__(self, datasource):
        self._datasource = datasource

    # XCloseListener
    def queryClosing(self, _source, ownership):
        # XXX: If it's the ownership we need to throw CloseVetoException
        if ownership:
            raise CloseVetoException()
        self._datasource.dispose()

    def notifyClosing(self, source):
        pass

    def disposing(self, source):
        pass


class DocumentListener(unohelper.Base,
                       XDocumentEventListener):
    def __init__(self, users, scheme):
        self._users = users
        self._scheme = scheme

    # XDocumentEventListener
    def documentEventOccured(self, event):
        if self._users is None:
            return
        name = event.EventName
        if name not in ('OnLoadFinished', 'OnSaveAsDone', 'OnPrepareUnload'):
            return
        doc = event.Source
        url = unquote(doc.getURL())
        if name == 'OnLoadFinished' and not url.startswith(self._scheme):
            return
        uid = doc.RuntimeUID
        self._users.pushEvent(name, uid, url)

    def disposing(self, _event):
        self._users = None
