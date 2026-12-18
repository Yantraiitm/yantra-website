# Backend database setup and Supabase migration

The backend uses `backend/instance/yantra.db` for local development when
`DATABASE_URL` is not set. Production should use a managed PostgreSQL database.
The backend accepts Supabase PostgreSQL connection URLs through `DATABASE_URL`
and uses the `psycopg` driver from `requirements.txt`.

## Migrate the current SQLite records

The data migration script copies every table represented by the backend models,
including users and role assignments, events and registrations, team members,
gallery images, blog posts, applications, courses, and contact messages. It
preserves existing IDs and password hashes, updates PostgreSQL ID sequences,
and refuses to copy into any non-empty app table.

1. Create a Supabase project and get its PostgreSQL connection URL. For the
   Render backend, use Supabase's **Session pooler** connection URL. Keep the
   URL private.
2. Identify the SQLite file that contains the data you want to keep. The local
   default is `backend/instance/yantra.db`. A Render free service's local
   SQLite file is ephemeral and may already have been discarded.
3. From a PowerShell terminal, run:

   ```powershell
   cd backend
   python -m pip install -r requirements.txt
   $env:SOURCE_SQLITE_PATH = 'instance/yantra.db'
   $secureUrl = Read-Host 'Supabase connection URL' -AsSecureString
   $pointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureUrl)
   try { $env:SUPABASE_DATABASE_URL = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($pointer) }
   finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($pointer) }
   python migrate_sqlite_to_supabase.py
   Remove-Item Env:SUPABASE_DATABASE_URL
   Remove-Variable secureUrl
   ```

   The script creates the app schema and copies data in one transaction. It
   prints row counts only, not record contents. The equivalent schema is in
   `backend/migrations/supabase_schema.sql`; the SQL defines tables, while the
   script transfers the rows from SQLite into PostgreSQL.
4. Verify the copied row counts in Supabase. Then set the Render backend's
   `DATABASE_URL` environment variable to the same Supabase URL and redeploy.
   Do not point the backend at Supabase before the copy: startup initializes
   missing roles and may seed default content in an empty database.
5. Keep Netlify's `VITE_API_BASE_URL` pointed at the Render API. The browser
   should continue calling Flask; it should not connect directly to PostgreSQL.

If the live database was only on Render's ephemeral filesystem and is already
gone, no migration tool can recover those lost rows. The local SQLite file can
still be migrated if it contains the content you need.

Image files uploaded to `backend/uploads` are filesystem assets, not database
rows, so this database migration does not copy the files themselves. The rows
and image URLs will be preserved; move those files to Supabase Storage or
another persistent file store separately if those uploads must survive Render
restarts too. Static images under `frontend/public` are already part of the
frontend deployment.
