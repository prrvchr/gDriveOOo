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

from com.sun.star.awt import XCallback

from ..unotool.helper import getCallBack

from threading import Timer
import time
import traceback


class Worker(unohelper.Base,
             XCallback):
    def __init__(self, ctx, callback, steps, *args):
        self._callback = callback
        self._steps = steps
        self._args = args
        self._delay = 1
        self._asyncCall = getCallBack(ctx)

    def start(self):
        self._call()

    def notify(self, _data):
        try:
            start = time.perf_counter()

            call = next(self._steps)
            self._args = call(*self._args)

            delay = (time.perf_counter() - start) * self._delay
            Timer(delay, self._call).start()

        except StopIteration:
            try:
                if self._callback:
                    self._callback(True, *self._args)
            except Exception:
                print("Worker.notify() StopIteration ERROR: %s" % traceback.format_exc())

        except Exception:
            try:
                if self._callback:
                    self._callback(False, *self._args)
            except Exception:
                print("Worker.notify() Exception ERROR: %s" % traceback.format_exc())

    def _call(self):
        self._asyncCall.addCallback(self, None)
