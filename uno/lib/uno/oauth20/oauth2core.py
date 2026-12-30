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

from ..unotool.helper import getPropertyValueSet
from ..unotool.helper import getInteractionHandler

from .oauth2lib import InteractionRequest


def getOAuth2UserName(ctx, source, url, message='', parent=None, context=''):
    username = ''
    handler = getInteractionHandler(ctx)
    if parent:
        handler.initialize(getPropertyValueSet(Parent=parent, Context=context))
    interaction = InteractionRequest(source, url, '', '', message)
    if handler.handleInteractionRequest(interaction):
        continuation = interaction.getContinuations()[-1]
        username = continuation.getUserName()
    return username


def getOAuth2Token(ctx, source, url, user, options='', parent=None, context=''):
    token = ''
    handler = getInteractionHandler(ctx)
    if parent:
        handler.initialize(getPropertyValueSet(Parent=parent, Context=context))
    interaction = InteractionRequest(source, url, user, options, '')
    if handler.handleInteractionRequest(interaction):
        continuation = interaction.getContinuations()[-1]
        token = continuation.getToken()
    return token
