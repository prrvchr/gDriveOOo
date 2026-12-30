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

from typing import Any
from typing import Callable
from typing import ClassVar
from typing import Dict
from typing import List
from typing import Optional


class Restart:
    _initial: ClassVar[Dict[str, Any]] = {}
    _saved: ClassVar[Dict[str, Any]] = {}
    _observers: ClassVar[List[Callable[[bool], None]]] = []

    def __init__(self, callback: Optional[Callable[[bool], None]] = None) -> None:
        self._current: Dict[str, Any] = {}
        self._callback = callback

    def register(self, key: str, value: Any) -> None:
        """Records the initial state of the session (only once) and the current state."""
        if key not in self._initial:
            self._initial[key] = value
            self._saved[key] = value
        self._current[key] = value
        self._notify()

    def update(self, key: str, value: Any) -> None:
        """Updates the current value when a change occurs in the interface."""
        self._current[key] = value
        self._notify()

    def reset(self) -> None:
        """Realigns the current values ​​with the last saved values ​​(Restore button)."""
        for key in self._current:
            if key in self._saved:
                self._current[key] = self._saved[key]
        self._notify()

    def commit(self) -> None:
        """Saves the validated values ​​(OK / Apply) and notifies observers."""
        self._saved.update(self._current)
        self._notify()
        needed = self.isNeeded()
        for observer in self._observers:
            observer(needed)

    def dispose(self) -> None:
        """Breaks the reference to the UI callback when closing the dialog."""
        self._callback = None

    @property
    def needed(self) -> bool:
        """True if an option (saved or in progress) differs from the state at startup."""
        other = any(self._initial[k] != v
                    for k, v in self._saved.items()
                    if k not in self._current)
        current = any(self._initial[k] != v
                      for k, v in self._current.items()
                      if k in self._initial)
        return other or current

    def _notify(self) -> None:
        if self._callback:
            self._callback(self.needed)

    @classmethod
    def addObserver(cls, callback: Callable[[bool], None]) -> None:
        if callback not in cls._observers:
            cls._observers.append(callback)
            callback(cls.isNeeded())

    @classmethod
    def removeObserver(cls, callback: Callable[[bool], None]) -> None:
        if callback in cls._observers:
            cls._observers.remove(callback)

    @classmethod
    def isNeeded(cls) -> bool:
        """True if at least one saved option differs from the state at startup."""
        return any(cls._initial[k] != v for k, v in cls._saved.items())
