-- Chapter 16: extend the same course table; do not use guided_project/schema.sql.
alter table public.jomcode_lesson_posts
  add column if not exists author_id uuid references auth.users(id),
  add column if not exists body text not null default '',
  add column if not exists created_at timestamptz not null default now(),
  add column if not exists updated_at timestamptz not null default now();
