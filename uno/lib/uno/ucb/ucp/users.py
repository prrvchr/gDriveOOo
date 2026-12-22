#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-25 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   Permission is hereby granted, free of charge, to any person obtaining            ║
║   a copy of this software and associated documentation files (the "Software"),     ║
║   to deal in the Software without restriction, including without limitation        ║
║   the rights to use, copy, modify, merge, publish, distribute, sublicense,         ║
║   and/or sell copies of the Software, and to permit persons to whom the Software   ║
║   is furnished to do so, subject to the following conditions:                      ║
║                                                                                    ║
║   The above copyright notice and this permission notice shall be included in       ║
║   all copies or substantial portions of the Software.                              ║
║                                                                                    ║
║   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,                  ║
║   EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES                  ║
║   OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.        ║
║   IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY             ║
║   CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,             ║
║   TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE       ║
║   OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.                                    ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

from ..lib.users import Users as BaseUsers

from ..replicator.helper import startReplicator

from urllib.parse import unquote


class Users(BaseUsers):
    _docs = {}

    def registerUrl(self, ctx, user, url):
        if user.addUrl(unquote(url)):
            startReplicator(ctx, users=self)

    def onDocumentLoaded(self, document):
        user = None
        uid = document.RuntimeUID
        url = unquote(document.getURL())
        with Users._lock:
            if uid in Users._docs:
                name, path = Users._docs.pop(uid)
                if path != url:
                    if (name, path) not in Users._docs.values():
                        user = self._releaseUrl(name, path)
                else:
                    Users._docs[uid] = (name, path)
                    return
            self._setDocumentUID(uid, url)
        if user is not None:
            user.clearSession()

    def onDocumentClosed(self, document):
        user = None
        uid = document.RuntimeUID
        with Users._lock:
            entry = Users._docs.pop(uid, None)
            if entry is not None:
                if entry not in Users._docs.values():
                    user = self._releaseUrl(*entry)
            else:
                # Fallback in case OnLoadFinished was missed (ie: opening from the desktop)
                user = self._getUserUrl(document)
        if user is not None:
            user.clearSession()

    def _setDocumentUID(self, uid, url):
        for u in Users._users.values():
            if u.hasUrl(url):
                Users._docs[uid] = (u.Name, url)
                break

    def _releaseUrl(self, name, url):
        user = Users._users.get(name)
        if user is not None and user.removeUrl(url):
            return user
        return None

    def _getUserUrl(self, document):
        url = unquote(document.getURL())
        for user in Users._users.values():
            if user.hasUrl(url):
                return self._releaseUrl(user.Name, url)
        return None
