-- Yantra backend schema for a new Supabase PostgreSQL project.
-- Run this in Supabase SQL Editor, or let migrate_sqlite_to_supabase.py
-- create the same schema from backend/models.py before copying rows.

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    name VARCHAR NOT NULL,
    email VARCHAR NOT NULL UNIQUE,
    password VARCHAR NOT NULL,
    fs_uniquifier VARCHAR NOT NULL UNIQUE,
    active BOOLEAN,
    skills VARCHAR(255),
    github_url VARCHAR(255),
    linkedin_url VARCHAR(255),
    image_url VARCHAR(500)
);

CREATE TABLE IF NOT EXISTS roles (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    name VARCHAR(80) UNIQUE,
    description VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS user_role (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    role_id INTEGER REFERENCES roles(id)
);

CREATE TABLE IF NOT EXISTS blog_posts (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    image_url VARCHAR(500),
    author_id INTEGER REFERENCES users(id),
    published BOOLEAN
);

CREATE TABLE IF NOT EXISTS applications (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL,
    phone VARCHAR(20),
    interest_domain VARCHAR(50),
    bio TEXT,
    status VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS events (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    title VARCHAR(200) NOT NULL,
    date TIMESTAMP NOT NULL,
    location VARCHAR(200),
    description TEXT,
    category VARCHAR(50),
    image_url VARCHAR(500),
    registration_url VARCHAR(500),
    max_attendees INTEGER
);

CREATE TABLE IF NOT EXISTS event_registrations (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    event_id INTEGER NOT NULL REFERENCES events(id) ON DELETE CASCADE,
    name VARCHAR(150) NOT NULL,
    email VARCHAR(254) NOT NULL,
    phone VARCHAR(32),
    CONSTRAINT uq_event_registration_email UNIQUE (event_id, email)
);
CREATE INDEX IF NOT EXISTS ix_event_registrations_event_id ON event_registrations(event_id);

CREATE TABLE IF NOT EXISTS team_members (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    name VARCHAR(150) NOT NULL,
    role VARCHAR(200) NOT NULL,
    description TEXT,
    skills TEXT,
    image_url VARCHAR(500),
    sort_order INTEGER,
    active BOOLEAN
);

CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    title VARCHAR(100) NOT NULL,
    level VARCHAR(50),
    tech_stack VARCHAR(200),
    description TEXT
);

CREATE TABLE IF NOT EXISTS gallery (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    image_url VARCHAR(500) NOT NULL,
    caption VARCHAR(200),
    category VARCHAR(50),
    sort_order INTEGER
);

CREATE TABLE IF NOT EXISTS contact_messages (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ,
    name VARCHAR(100),
    email VARCHAR(120),
    message TEXT
);

-- Flask is the only application API for these tables. Block direct browser
-- Data API access to users, admin roles, applications, and all other records.
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.roles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.user_role ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.blog_posts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.applications ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.events ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.event_registrations ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.team_members ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.courses ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.gallery ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contact_messages ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON TABLE public.users, public.roles, public.user_role,
    public.blog_posts, public.applications, public.events,
    public.event_registrations, public.team_members, public.courses,
    public.gallery, public.contact_messages FROM anon, authenticated;

REVOKE ALL ON SEQUENCE public.users_id_seq, public.roles_id_seq,
    public.user_role_id_seq, public.blog_posts_id_seq, public.applications_id_seq,
    public.events_id_seq, public.event_registrations_id_seq,
    public.team_members_id_seq, public.courses_id_seq, public.gallery_id_seq,
    public.contact_messages_id_seq FROM anon, authenticated;

ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public
    REVOKE ALL ON TABLES FROM anon, authenticated;
ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public
    REVOKE ALL ON SEQUENCES FROM anon, authenticated;
