"""Upload local team/gallery assets to Supabase Storage and update DB URLs.

Run from the repository root after installing backend/requirements.txt. The
target bucket must already exist and be public. This script is safe to rerun:
objects are upserted and database URLs are changed only after files upload.
"""

import mimetypes
import os
import socket
import sys
import ipaddress
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlparse
from urllib.request import Request, urlopen

from dotenv import load_dotenv
from sqlalchemy import create_engine, select, update
from sqlalchemy.engine import make_url

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / 'backend'
load_dotenv(BACKEND / '.env')

from extensions import db
from models import BlogPost, Event, GalleryImage, TeamMember
from services.supabase_storage import (
    StorageConfigurationError,
    key_from_public_url,
    public_url,
    upload_bytes,
)


IMAGE_EXTENSIONS = {'.avif', '.bmp', '.gif', '.heic', '.heif', '.jpeg', '.jpg', '.png', '.svg', '.tif', '.tiff', '.webp'}
IMAGE_MODELS = (TeamMember, GalleryImage, Event, BlogPost)
MAX_REMOTE_IMAGE_BYTES = 20 * 1024 * 1024


def database_url():
    value = os.environ.get('DATABASE_URL', '').strip()
    if not value:
        raise RuntimeError('DATABASE_URL is required. Set it to the Supabase PostgreSQL connection URL.')
    url = make_url(value)
    if url.drivername in {'postgres', 'postgresql'}:
        url = url.set(drivername='postgresql+psycopg')
    if not url.drivername.startswith('postgresql+'):
        raise RuntimeError('DATABASE_URL must use PostgreSQL.')
    return url


def upload_tree(source_dir, object_prefix):
    if not source_dir.exists():
        return set()
    uploaded = set()
    for path in sorted(source_dir.rglob('*')):
        if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        relative = path.relative_to(source_dir).as_posix()
        object_key = f'{object_prefix}/{relative}'
        content_type = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
        upload_bytes(object_key, path.read_bytes(), content_type, upsert=True)
        uploaded.add(object_key)
    return uploaded


def database_object_key(image_url):
    if not isinstance(image_url, str) or not image_url:
        return None
    path = unquote(urlparse(image_url).path)
    for prefix in ('/img/team/', '/img/gallery/'):
        if path.startswith(prefix):
            return path.lstrip('/')
    if path.startswith('/api/uploads/'):
        filename = Path(path).name
        if filename and filename not in {'.', '..'}:
            return f'uploads/{filename}'
    return None


def remote_image_url(image_url, model, row_id):
    if not isinstance(image_url, str) or not image_url.startswith(('https://', 'http://')):
        return None
    if key_from_public_url(image_url):
        return None

    parsed = urlparse(image_url)
    if not parsed.hostname:
        return None
    try:
        addresses = {ipaddress.ip_address(item[4][0]) for item in socket.getaddrinfo(parsed.hostname, parsed.port or (443 if parsed.scheme == 'https' else 80))}
    except (OSError, ValueError):
        return None
    if not addresses or any(not address.is_global for address in addresses):
        return None

    request = Request(image_url, headers={'User-Agent': 'YantraMediaMigration/1.0'})
    try:
        with urlopen(request, timeout=30) as response:
            content_type = response.headers.get_content_type()
            if not content_type.startswith('image/'):
                return None
            contents = response.read(MAX_REMOTE_IMAGE_BYTES + 1)
    except (HTTPError, URLError, TimeoutError, OSError, ValueError):
        return None

    if len(contents) > MAX_REMOTE_IMAGE_BYTES:
        return None
    suffix = Path(urlparse(image_url).path).suffix.lower()
    if suffix not in IMAGE_EXTENSIONS:
        suffix = mimetypes.guess_extension(content_type) or '.img'
        if suffix == '.jpe':
            suffix = '.jpg'
    object_key = f'migrated/{model.__tablename__}/{row_id}{suffix}'
    upload_bytes(object_key, contents, content_type, upsert=True)
    return public_url(object_key)


def main():
    try:
        # Fail early before uploading anything when storage credentials are absent.
        public_url('configuration-check')
    except StorageConfigurationError as error:
        raise RuntimeError(str(error)) from error

    target_database_url = database_url()
    uploaded = set()
    uploaded |= upload_tree(BACKEND / 'uploads', 'uploads')
    uploaded |= upload_tree(ROOT / 'frontend' / 'public' / 'img' / 'team', 'img/team')
    uploaded |= upload_tree(ROOT / 'frontend' / 'public' / 'img' / 'gallery', 'img/gallery')

    engine = create_engine(target_database_url, pool_pre_ping=True)
    changed = {model.__tablename__: 0 for model in IMAGE_MODELS}
    unmatched = {model.__tablename__: 0 for model in IMAGE_MODELS}
    try:
        updates = []
        rows_by_model = {}
        with engine.connect() as connection:
            for model in IMAGE_MODELS:
                table = model.__table__
                rows_by_model[model] = connection.execute(
                    select(table.c.id, table.c.image_url)
                ).all()

        for model in IMAGE_MODELS:
            table = model.__table__
            for row_id, image in rows_by_model[model]:
                object_key = database_object_key(image)
                if object_key and object_key in uploaded:
                    updates.append((table, row_id, public_url(object_key)))
                    continue
                if model in (TeamMember, GalleryImage):
                    try:
                        migrated_url = remote_image_url(image, model, row_id)
                    except Exception:
                        migrated_url = None
                    if migrated_url:
                        updates.append((table, row_id, migrated_url))
                    elif image and not key_from_public_url(image):
                        unmatched[table.name] += 1
                elif object_key:
                    unmatched[table.name] += 1

        with engine.begin() as connection:
            for table, row_id, image_url in updates:
                connection.execute(
                    update(table).where(table.c.id == row_id).values(image_url=image_url)
                )
                changed[table.name] += 1
    finally:
        engine.dispose()

    print(f'Uploaded {len(uploaded)} local image files to Supabase Storage.')
    for table_name in changed:
        print(f'{table_name}: updated {changed[table_name]} database image URL(s); {unmatched[table_name]} local reference(s) need review.')
    print('Files and database URLs are now served from the configured public Supabase bucket.')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Image migration stopped: {error}', file=sys.stderr)
        raise SystemExit(1) from error
