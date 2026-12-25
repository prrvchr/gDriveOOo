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

import uno

from com.sun.star.ucb.ChangeAction import INSERT            # noqa
from com.sun.star.ucb.ChangeAction import UPDATE            # noqa
from com.sun.star.ucb.ChangeAction import MOVE              # noqa
from com.sun.star.ucb.ChangeAction import DELETE            # noqa

from com.sun.star.ucb.ContentProperties import TITLE        # noqa
from com.sun.star.ucb.ContentProperties import CONTENT      # noqa
from com.sun.star.ucb.ContentProperties import TRASHED      # noqa

from .provider import Provider

from .runner.error import RunnerException
from .runner.task import Task

from .unotool.resource import Resource

from .dbtool.helper import currentDateTimeInTZ
from .dbtool.helper import getDateTimeToString

from .unotool.helper import getConfiguration

from .configuration import g_identifier

from time import sleep
import traceback


class Synchronize(Task):
    def __init__(self, ctx, callback, database, users, *, end, **_kwargs):
        super().__init__(ctx, 'Synchronize', callback)
        self._ctx = ctx
        self._users = users
        self._full = 2
        self._fullPull = False
        self._database = database
        self._provider = None
        self._config = getConfiguration(ctx, g_identifier)
        self._snapshot = []
        self._pushed = []
        self._result = ()
        self._share_result = ()
        self._log = ()
        self.total = 4
        size = self._users.countSession()
        self._resources = {1: Resource(10101, lambda _: (size, )),
                           2: Resource(10102, lambda x: (x.total, )),
                           4: Resource(10304),
                           5: Resource(10103),
                           6: Resource(10203)}
        self.steps = self._getSteps(ctx, end, size)

    def fullPull(self):
        return self._fullPull

    def getStepFinalize(self):
        return self._getStepFinalize()

    # --- Générateurs d'étapes ---
    def _getSteps(self, ctx, end, size):
        yield self._getStepGetStepCount(ctx, end, size)
        yield self._getStepLogCount()
        yield from self._getSubSteps(end)
        yield self._getStepFinalize()

    def _getSubSteps(self, end):
        policy = self._getPolicy()
        if policy == self._getSynchronizePolicy('NONE_IS_MASTER'):
            yield self._getStepNoop(10302)
        elif self._provider.isOffLine():
            yield self._getStepNoop(10303)
        else:
            reset = self._config.getByName('ResetSync')
            full = reset == self._full
            share = self._getShareSetting()
            yield self._getStepClearResetSetting(reset)

            for user, is_new, start, items in self._snapshot:
                yield self._getStepNoop(10401, user.Name)
                if is_new or reset:
                    yield from self._getInitSteps(user, full, share)
                elif policy == self._getSynchronizePolicy('SERVER_IS_MASTER'):
                    yield from self._getPullSteps(user)
                    yield from self._getPushSteps(user, start, end, items)
                elif policy == self._getSynchronizePolicy('CLIENT_IS_MASTER'):
                    yield from self._getPushSteps(user, start, end, items)
                    yield from self._getPullSteps(user)
                yield self._getStepEndUser(user)

    def _getInitSteps(self, user, full, share):
        if self._provider.GenerateIds:
            yield self._getStepCheckNewId(user)
            if self._log:
                yield self._getStepLog(*self._log)
        yield self._getStepInitUser(user, full, share)
        if share:
            yield self._getStepLog(10802, self._share_result)
        yield self._getStepLog(10803, self._result)
        yield self._getStepNoop(10804, user.Name)

    def _getPullSteps(self, user):
        if self._provider.GenerateIds:
            yield self._getStepCheckNewId(user)
            if self._log:
                yield self._getStepLog(*self._log)
        yield self._getStepPullUser(user)
        yield self._getStepLog(10702, self._result)
        yield self._getStepNoop(10703, user.Name)

    def _getPushSteps(self, user, start, end, items):
        if items:
            yield self._getStepStartPush(user)
            for item in items:
                yield self._getStepPushItem(user, item, start, end)
                if self._log:
                    yield self._getStepLog(*self._log)
            yield self._getStepEndPush(user, len(items))
            yield self._getStepNoop(10504, user.Name)

    # --- Étapes atomiques (Exécution) ---
    def stepGetStepCount(self, ctx, end):
        self._provider = Provider(ctx)
        self._snapshot = []
        self._log = ()
        for user in self._users.getUsers():
            if user.hasSession():
                is_new = self._isNewUser(user)
                start = user.TimeStamp
                items = [] if is_new else list(self._database.getPushItems(user.Id, start, end))
                self._snapshot.append((user, is_new, start, items))
        self.total += sum(1 for _ in self._getSubSteps(end)) - 1

    def stepClearResetSetting(self, reset):
        if reset:
            config = getConfiguration(self._ctx, g_identifier, True)
            config.replaceByName('ResetSync', 0)
            if config.hasPendingChanges():
                config.commitChanges()

    def stepCheckNewId(self, user):
        if user.isDisposed():
            return
        try:
            self._log = ()
            if not self._provider.GenerateIds:
                user.CanAddChild = True
                return
            if self._provider.isOffLine():
                user.CanAddChild = self._database.countIdentifier(user.Id) > 0
                return
            count = self._database.countIdentifier(user.Id)
            if count < min(self._provider.IdentifierRange):
                total, msg = self._provider.pullNewIdentifiers(user)
                if total:
                    self._log = (10704, (user.Name, count, total))
                else:
                    self._log = (10705, (user.Name, msg))
            user.CanAddChild = True
        except Exception as e:
            raise RunnerException(e, traceback.format_exc())

    def stepInitUser(self, user, full, share):
        if user.isDisposed():
            return
        try:
            count, download, pages, count2, download2, pages2, token = self._provider.firstPull(user, full)
            if share:
                self._share_result = (user.Name, count, download, pages)
            self._provider.initUser(user, token)
            self._result = (user.Name, count2, download2, pages2, user.Token)
            user.TimeStamp = currentDateTimeInTZ()
            self._fullPull = True
        except Exception as e:
            raise RunnerException(e, traceback.format_exc())

    def stepPullUser(self, user):
        if user.isDisposed():
            return
        try:
            count, download, pages, token = self._provider.pullUser(user)
            self._result = (user.Name, count, download, pages, token)
            if token:
                user.Token = token
        except Exception as e:
            raise RunnerException(e, traceback.format_exc())

    def stepStartPush(self):
        self._pushed = []
        sleep(0.05)

    def stepPushItem(self, user, item, start, end):
        if user.isDisposed():
            return
        try:
            self._log = (10501, (user.Name, ))
            metadata = self._database.getMetaData(user, item.get('Id'))
            pushed = self._pushItem(user, item, metadata, start, end)
            if pushed is None:
                modified = getDateTimeToString(metadata.get('DateModified'))
                msg = self.resolveString(10502, metadata.get('Title'), modified, metadata.get('Id'))
                raise RunnerException(msg, '')
            self._pushed.append(pushed)
        except RunnerException:
            raise
        except Exception as e:
            raise RunnerException(e, traceback.format_exc())

    def stepEndPush(self, user):
        if user.isDisposed():
            return
        try:
            timestamp = self._database.updatePushItems(user.Id, self._pushed)
            if timestamp is not None:
                user.TimeStamp = timestamp
            self._pushed.clear()
        except Exception as e:
            raise RunnerException(e, traceback.format_exc())

    def stepEndUser(self, user):
        user.resetSync()
        sleep(0.05)

    def stepNoop(self):
        sleep(0.05)

    def stepFinalize(self):
        self._snapshot.clear()
        self._pushed.clear()

    # --- Fabriques de tuples d'étapes ---
    def _getStepGetStepCount(self, ctx, end, size):
        return 10201, (size, ), self.stepGetStepCount, ctx, end

    def _getStepLogCount(self):
        return 10202, (self.total - 3, ), self.stepNoop

    def _getStepClearResetSetting(self, reset):
        return 10301, (), self.stepClearResetSetting, reset

    def _getStepCheckNewId(self, user):
        return 10706, (user.Name, ), self.stepCheckNewId, user

    def _getStepInitUser(self, user, full, share):
        return 10801, (user.Name, ), self.stepInitUser, user, full, share

    def _getStepPullUser(self, user):
        return 10701, (user.Name, ), self.stepPullUser, user

    def _getStepStartPush(self, user):
        return 10501, (user.Name, ), self.stepStartPush

    def _getStepPushItem(self, user, item, start, end):
        return 10501, (user.Name, ), self.stepPushItem, user, item, start, end

    def _getStepEndPush(self, user, count):
        return 10503, (user.Name, count), self.stepEndPush, user

    def _getStepEndUser(self, user):
        return 10402, (user.Name, ), self.stepEndUser, user

    def _getStepLog(self, resource, args):
        return resource, args, self.stepNoop

    def _getStepNoop(self, resource, *args):
        return resource, args, self.stepNoop

    def _getStepFinalize(self):
        return 10304, (), self.stepFinalize

    # --- Méthodes métier ---
    def _pushItem(self, user, item, metadata, start, end):
        itemid = item.get('Id')
        newid = None
        timestamp = item.get('TimeStamp')
        action = item.get('ChangeAction')
        chunk, retry, delay = self._getUploadSetting()
        if action & INSERT:
            created = getDateTimeToString(metadata.get('DateCreated'))
            if metadata.get('IsFolder'):
                newid = self._provider.createFolder(user, itemid, metadata)
                self._log = (10601, (metadata.get('Title'), created))
            elif metadata.get('IsDocument'):
                newid, args = self._provider.uploadFile(10604, user, itemid, metadata, created, chunk, retry, delay, True)
                self._log = (args[0], args[1:])
        elif action & UPDATE:
            for prop in self._database.getPushProperties(user.Id, itemid, start, end):
                properties = prop.get('Properties')
                modified = getDateTimeToString(metadata.get('DateModified'))
                if properties & TITLE:
                    newid = self._provider.updateName(user.Request, itemid, metadata)
                    self._log = (10602, (metadata.get('Title'), modified))
                elif properties & CONTENT:
                    newid, args = self._provider.uploadFile(10604, user, itemid, metadata, modified, chunk, retry, delay, False)
                    self._log = (args[0], args[1:])
                elif properties & TRASHED:
                    newid = self._provider.updateTrashed(user.Request, itemid, metadata)
                    self._log = (10603, (metadata.get('Title'), modified))
        elif action & MOVE:
            self._database.getItemParentIds(itemid, metadata, start, end)
            newid = self._provider.updateParents(user.Request, itemid, metadata)
        elif action & DELETE:
            newid = self._provider.updateTrashed(user.Request, itemid, metadata)
            self._log = (10603, (metadata.get('Title'), timestamp))
        return newid

    def _isNewUser(self, user):
        return len(user.Token) == 0

    def _getPolicy(self):
        policy = self._config.getByName('SynchronizePolicy')
        return self._getSynchronizePolicy(policy)

    def _getSynchronizePolicy(self, policy):
        try:
            return uno.getConstantByName('com.sun.star.ucb.SynchronizePolicy.%s' % policy)
        except Exception:
            return uno.Enum('com.sun.star.ucb.SynchronizePolicy', policy)

    def _getUploadSetting(self):
        node = self._config.getByName('Upload')
        return node.getByName('Chunk'), node.getByName('Retry'), node.getByName('Delay')

    def _getShareSetting(self):
        return self._config.getByName('SharedDocuments')
