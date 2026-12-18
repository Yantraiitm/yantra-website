"""Small server-side client for the public Supabase Storage bucket."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlparse
from urllib.request import Request, urlopen

from flask import current_app, has_app_context


class StorageConfigurationError(RuntimeError):
    pass


class StorageRequestError(RuntimeError):
    pass


def _settings():
    def setting(name, default=''):
        if has_app_context() and name in current_app.config:
            return current_app.config[name]
        return os.environ.get(name, default)

    base_url = setting('SUPABASE_URL').rstrip('/')
    secret = setting('SUPABASE_SERVICE_ROLE_KEY')
    bucket = setting('SUPABASE_STORAGE_BUCKET', 'yantra-media') or 'yantra-media'
    if not base_url or not secret:
        raise StorageConfigurationError(
            'Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY on the backend to enable persistent image uploads.'
        )
    return base_url, secret, bucket


def public_url(object_key):
    base_url, _, bucket = _settings()
    encoded_key = quote(object_key.lstrip('/'), safe='/')
    return f'{base_url}/storage/v1/object/public/{quote(bucket, safe="")}/{encoded_key}'


def upload_bytes(object_key, contents, content_type, upsert=True):
    base_url, secret, bucket = _settings()
    encoded_key = quote(object_key.lstrip('/'), safe='/')
    request = Request(
        f'{base_url}/storage/v1/object/{quote(bucket, safe="")}/{encoded_key}',
        data=contents,
        headers={
            'apikey': secret,
            'Authorization': f'Bearer {secret}',
            'Content-Type': content_type or 'application/octet-stream',
            'x-upsert': 'true' if upsert else 'false',
        },
        method='POST',
    )
    try:
        with urlopen(request, timeout=90) as response:
            response.read()
    except HTTPError as error:
        # Do not include request headers or credentials in the raised error.
        raise StorageRequestError(f'Supabase Storage upload failed with HTTP {error.code}.') from error
    except URLError as error:
        raise StorageRequestError('Could not reach Supabase Storage.') from error
    return public_url(object_key)


def delete_object(object_key):
    base_url, secret, bucket = _settings()
    payload = json.dumps({'prefixes': [object_key.lstrip('/')]}, separators=(',', ':')).encode('utf-8')
    request = Request(
        f'{base_url}/storage/v1/object/{quote(bucket, safe="")}',
        data=payload,
        headers={
            'apikey': secret,
            'Authorization': f'Bearer {secret}',
            'Content-Type': 'application/json',
        },
        method='DELETE',
    )
    try:
        with urlopen(request, timeout=30) as response:
            response.read()
    except HTTPError as error:
        if error.code != 404:
            raise StorageRequestError(f'Supabase Storage delete failed with HTTP {error.code}.') from error
    except URLError as error:
        raise StorageRequestError('Could not reach Supabase Storage.') from error


def key_from_public_url(image_url):
    if not isinstance(image_url, str) or not image_url:
        return None
    try:
        base_url, _, bucket = _settings()
        image = urlparse(image_url)
        base = urlparse(base_url)
    except (ValueError, StorageConfigurationError):
        return None
    prefix = f'/storage/v1/object/public/{bucket}/'
    if image.netloc != base.netloc or not image.path.startswith(prefix):
        return None
    return unquote(image.path[len(prefix):])
