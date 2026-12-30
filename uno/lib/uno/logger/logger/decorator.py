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

from com.sun.star.logging.LogLevel import SEVERE

from com.sun.star.frame import TerminationVetoException

from com.sun.star.util import CloseVetoException

from .helper import getLogger

from ..configuration import g_basename
from ..configuration import g_errorlog

import functools
import traceback


def log_exception(resource, basename=g_basename, default=None):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            try:
                return func(self, *args, **kwargs)
            except (CloseVetoException, TerminationVetoException):
                raise
            except Exception as e:
                name = e.__class__.__name__
                trace = traceback.format_exc()
                try:
                    getLogger(self._ctx, g_errorlog, basename).logr(SEVERE, resource, name, trace)
                except Exception:
                    pass
                return default
        return wrapper
    return decorator
