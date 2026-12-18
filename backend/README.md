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

## Move team and gallery images to Supabase Storage

Create a **public** bucket named `yantra-media` in Supabase Storage. Public
means visitors can view image URLs; uploads and deletes still use the private
server-side secret API key. Supabase describes this public-bucket behavior in
its [Storage docs](https://supabase.com/docs/guides/storage/buckets/fundamentals).

Set these backend environment variables in local `backend/.env` and in the
Render backend service:

- `SUPABASE_URL`: the project URL, such as `https://<project-ref>.supabase.co`
- `SUPABASE_SECRET_KEY`: the server-side secret API key (`sb_secret_...`)
- `SUPABASE_STORAGE_BUCKET=yantra-media`

Never put the secret key in Netlify or a `VITE_` variable. From the
repository root, after the bucket and backend variables are ready, run:

```powershell
python -m pip install -r backend/requirements.txt
python backend/migrate_images_to_supabase.py
```

The script uploads local images it finds in `backend/uploads`,
`frontend/public/img/team`, and `frontend/public/img/gallery`, then updates
matching team, gallery, event, and blog image URLs in Supabase Postgres. The
team and gallery source images were removed from `frontend/public` after their
successful upload; they now load from Supabase Storage. Other media such as
gallery videos stay in the frontend deployment.

In Netlify, set the public build variables `VITE_SUPABASE_URL` and
`VITE_SUPABASE_STORAGE_BUCKET=yantra-media`, then redeploy the frontend. The
gallery and team pages will resolve their bundled `/img/team/...` and
`/img/gallery/...` paths to Supabase Storage URLs. New admin image uploads also
go directly to the bucket, and the database stores the resulting public URL.
