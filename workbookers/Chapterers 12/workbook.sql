-- Chapter 12 shared setup — run once in Supabase SQL Editor
create schema if not exists lesson12;
create table if not exists lesson12.posts (
  id integer primary key,
  title text not null,
  views integer not null default 0
);
alter table lesson12.posts enable row level security;

-- Worked example 1: insert records
insert into lesson12.posts (id, title, views)
values (1, 'Hello', 3), (2, 'Launch', 12);
select count(*) as post_count from lesson12.posts;

-- Worked example 2: select and filter
select id, title
from lesson12.posts
where views >= 10
order by id;

-- Worked example 3: update a record
update lesson12.posts
set title = 'Launch day'
where id = 2;
select title from lesson12.posts where id = 2;

-- Worked example 4: delete and inspect
delete from lesson12.posts where id = 1;
select id, title from lesson12.posts order by id;
