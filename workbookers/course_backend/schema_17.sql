-- Chapter 17: extend the course table and create a separate public image bucket.
alter table public.jomcode_lesson_posts add column if not exists image_path text;
insert into storage.buckets(id, name, public)
values ('course-images', 'course-images', true)
on conflict (id) do nothing;
-- Public reads need a policy; uploads/removal use the private server key.
drop policy if exists "Course image reads" on storage.objects;
create policy "Course image reads" on storage.objects for select
  to anon, authenticated using (bucket_id = 'course-images');
