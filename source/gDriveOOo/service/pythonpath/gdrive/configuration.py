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

# Provider configuration
g_scheme = 'vnd-google'
g_extension = 'gDriveOOo'
g_identifier = f'io.github.prrvchr.{g_extension}'

g_provider = 'Google'
g_host = 'www.googleapis.com'
g_version = 'v3'
g_url = f'https://{g_host}/drive/{g_version}'
g_upload = f'https://{g_host}/upload/drive/{g_version}/files'

g_userkeys = ('permissionId', 'emailAddress', 'displayName')
g_userfields = 'user(%s)' % ','.join(g_userkeys)
g_capabilitykeys = ('canAddChildren', 'canRename', 'canEdit', 'canReadRevisions')
g_itemkeys = ('id', 'name', 'createdTime', 'modifiedTime', 'mimeType', 'size', 'trashed', 'parents', 'capabilities')
g_itemfields = '%s(%s)' % (','.join(g_itemkeys), ','.join(g_capabilitykeys))
g_childfields = 'kind,nextPageToken,files(%s)' % g_itemfields

# Data  minimun chunk: 262144 (256Ko) no more uploads if less... (must be a multiple of 64Ko)
g_chunk = 256 * 1024
g_pages = 200
g_IdentifierRange = (10, 50)

g_ucpfolder = 'application/vnd.google-apps.folder'
g_ucplink   = 'application/vnd.google-apps.link'  # noqa

g_doc_map = {'application/vnd.google-apps.document':     'application/vnd.oasis.opendocument.text',             # noqa
             'application/vnd.google-apps.spreadsheet':  'application/vnd.oasis.opendocument.spreadsheet',      # noqa
             'application/vnd.google-apps.presentation': 'application/vnd.oasis.opendocument.presentation',     # noqa
             'application/vnd.google-apps.drawing':      'application/vnd.oasis.opendocument.graphics'}         # noqa

g_basename = 'ContentProvider'
g_defaultlog = f'{g_identifier}.Drive'
g_synclog = f'{g_identifier}.Replicator'
g_errorlog = f'{g_identifier}.Error'
