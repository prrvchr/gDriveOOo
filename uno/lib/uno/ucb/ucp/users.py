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

from ..listener import DocumentListener

from ..unotool.callback import CallBack

from ..replicator.helper import startReplicator

from ..unotool.helper import createService
from ..unotool.helper import getCallBack

from ..configuration import g_scheme

from collections import deque
from urllib.parse import unquote


class Users(BaseUsers):
    _docs = {}
    _events = deque()
    _listener = None

    def pushEvent(self, name, uid, url):
        Users._events.append((name, uid, url))

    def registerUrl(self, ctx, user, url):
        with Users._lock:
            if Users._listener is None:
                Users._listener = DocumentListener(self, g_scheme + '://')
                broadcaster = createService(ctx, 'com.sun.star.frame.GlobalEventBroadcaster')
                broadcaster.addDocumentEventListener(Users._listener)
        self.drainEvents(ctx)
        if user.addUrl(unquote(url)):
            getCallBack(ctx).addCallback(CallBack(startReplicator, ctx, users=self), None)

    def drainEvents(self, ctx):
        while True:
            try:
                name, uid, url = Users._events.popleft()
            except IndexError:
                break
            if name == 'OnPrepareUnload':
                self._onDocumentClosed(ctx, uid, url)
            else:
                self._onDocumentLoaded(ctx, uid, url)

    def _onDocumentLoaded(self, ctx, uid, url):
        user = None
        with Users._lock:
            if uid in Users._docs:
                name, path = Users._docs.pop(uid)
                if path != url:
                    if (name, path) not in Users._docs.values():
                        user = self._releaseUrl(ctx, name, path)
                else:
                    Users._docs[uid] = (name, path)
                    return
            self._setDocumentUID(uid, url)
        if user is not None:
            user.clearSession()

    def _onDocumentClosed(self, ctx, uid, url):
        user = None
        with Users._lock:
            entry = Users._docs.pop(uid, None)
            if entry is not None:
                if entry not in Users._docs.values():
                    user = self._releaseUrl(ctx, *entry)
            elif url:
                user = self._getUserByUrl(ctx, url)
        if user is not None:
            user.clearSession()

    def _setDocumentUID(self, uid, url):
        for u in Users._users.values():
            if u.hasUrl(url):
                Users._docs[uid] = (u.Name, url)
                break

    def _getUserByUrl(self, ctx, url):
        for user in Users._users.values():
            if user.hasUrl(url):
                return self._releaseUrl(ctx, user.Name, url)
        return None

    def _releaseUrl(self, ctx, name, url):
        user = Users._users.get(name)
        if user is not None and user.removeUrl(url):
            # If no users have an active URL anymore, the listener is removed.
            if not any(u.hasUrls() for u in Users._users.values()):
                self._removeListener(ctx)
            return user
        return None

    def _removeListener(self, ctx):
        # Called under Users._lock from _releaseUrl
        if Users._listener is not None:
            try:
                broadcaster = createService(ctx, 'com.sun.star.frame.GlobalEventBroadcaster')
                broadcaster.removeDocumentEventListener(Users._listener)
            except Exception:
                pass
            finally:
                Users._listener = None
                Users._events.clear()
