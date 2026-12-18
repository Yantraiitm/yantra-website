"""Copy the current SQLite database into an empty Supabase PostgreSQL database.

Run from the backend directory after installing requirements:

    $env:SOURCE_SQLITE_PATH = 'instance/yantra.db'
    $secureUrl = Read-Host 'Supabase URL' -AsSecureString
    $env:SUPABASE_DATABASE_URL = [System.Net.NetworkCredential]::new('', $secureUrl).Password
    python migrate_sqlite_to_supabase.py

The script does not start the Flask app, seed demo content, or print row data.
It refuses to write into any non-empty target table.
"""

import os
import sys
from pathlib import Path

from sqlalchemy import MetaData, create_engine, inspect, select, text
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import ArgumentError

from extensions import db
import models  # noqa: F401 - registers every model with db.metadata


def postgres_url(value):
    if not value or not value.strip():
        raise ValueError('SUPABASE_DATABASE_URL is empty. Re-enter the Supabase connection URL and retry.')
    try:
        url = make_url(value.strip())
    except ArgumentError as error:
        raise ValueError('SUPABASE_DATABASE_URL is not a valid URL. Copy the PostgreSQL URL from Supabase Connect.') from error
    if url.drivername in {'postgres', 'postgresql'}:
        url = url.set(drivername='postgresql+psycopg')
    if not url.drivername.startswith('postgresql+'):
        raise ValueError('SUPABASE_DATABASE_URL must be a PostgreSQL URL.')
    return url


def main():
    source_path = Path(os.environ.get('SOURCE_SQLITE_PATH', 'instance/yantra.db')).expanduser().resolve()
    target_value = os.environ.get('SUPABASE_DATABASE_URL', '').strip()
    if not target_value:
        raise ValueError('Set SUPABASE_DATABASE_URL to the Supabase PostgreSQL connection URL.')
    if not source_path.is_file():
        raise FileNotFoundError(f'SQLite source database was not found: {source_path}')

    source_url = URL.create('sqlite+pysqlite', database=str(source_path))
    target_url = postgres_url(target_value)
    source_engine = create_engine(source_url)
    target_engine = create_engine(target_url, pool_pre_ping=True)

    try:
        source_tables = set(inspect(source_engine).get_table_names())
        source_metadata = MetaData()
        source_metadata.reflect(bind=source_engine, only=sorted(source_tables))
        target_tables = set(db.metadata.tables)
        unmapped = source_tables - target_tables
        if unmapped:
            raise RuntimeError(f'Source has tables not represented by backend models: {", ".join(sorted(unmapped))}')

        missing = target_tables - source_tables
        if missing:
            raise RuntimeError(f'Source is missing expected tables: {", ".join(sorted(missing))}')

        db.metadata.create_all(target_engine)
        with target_engine.begin() as target_connection:
            for table in db.metadata.sorted_tables:
                target_connection.exec_driver_sql(
                    f'ALTER TABLE "{table.name}" ENABLE ROW LEVEL SECURITY'
                )
                target_connection.exec_driver_sql(
                    f'REVOKE ALL ON TABLE "{table.name}" FROM anon, authenticated'
                )
                target_connection.exec_driver_sql(
                    f'REVOKE ALL ON SEQUENCE "{table.name}_id_seq" FROM anon, authenticated'
                )
                if target_connection.execute(select(table.c.id).select_from(table).limit(1)).first():
                    raise RuntimeError(
                        f'Supabase table {table.name!r} is not empty. Migration stopped without copying rows; '
                        'use an empty target database.'
                    )

        copied = {}
        with source_engine.connect() as source_connection, target_engine.begin() as target_connection:
            for table in db.metadata.sorted_tables:
                source_table = source_metadata.tables[table.name]
                source_columns = {column.name for column in source_table.columns}
                target_columns = {column.name for column in table.columns}
                unexpected_columns = source_columns - target_columns
                if unexpected_columns:
                    raise RuntimeError(
                        f'Source table {table.name!r} has unmapped columns: {", ".join(sorted(unexpected_columns))}'
                    )

                result = source_connection.execute(select(source_table))
                rows = result.mappings()
                batch = []
                copied[table.name] = 0
                for source_row in rows:
                    batch.append({key: value for key, value in source_row.items() if key in target_columns})
                    if len(batch) >= 500:
                        target_connection.execute(table.insert(), batch)
                        copied[table.name] += len(batch)
                        batch.clear()
                if batch:
                    target_connection.execute(table.insert(), batch)
                    copied[table.name] += len(batch)

                if 'id' in table.columns and table.c.id.primary_key:
                    target_connection.execute(
                        text(
                            "SELECT setval(pg_get_serial_sequence(:table_name, 'id'), "
                            "COALESCE(MAX(id), 1), MAX(id) IS NOT NULL) FROM \"" + table.name + "\""
                        ),
                        {'table_name': table.name},
                    )

            target_connection.exec_driver_sql(
                'ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public '
                'REVOKE ALL ON TABLES FROM anon, authenticated'
            )
            target_connection.exec_driver_sql(
                'ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public '
                'REVOKE ALL ON SEQUENCES FROM anon, authenticated'
            )

        print('Migration completed. Rows copied:')
        for table_name, row_count in copied.items():
            print(f'  {table_name}: {row_count}')
        print('Verify the records in Supabase before pointing the live backend at this database.')
    finally:
        source_engine.dispose()
        target_engine.dispose()


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Migration stopped: {error}', file=sys.stderr)
        raise SystemExit(1) from error
