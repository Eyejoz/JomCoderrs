-- Chapter 13 shared setup — run once in Supabase SQL Editor
create schema if not exists lesson13;
create table if not exists lesson13.authors (
  id integer primary key, name text not null
);
create table if not exists lesson13.posts (
  id integer primary key,
  author_id integer references lesson13.authors(id),
  title text not null check (length(trim(title)) between 1 and 160)
);
alter table lesson13.authors enable row level security;
alter table lesson13.posts enable row level security;

-- Worked example 1: related rows
insert into lesson13.authors values (1, 'Ada'), (2, 'Lin');
insert into lesson13.posts values (10, 1, 'Hello'), (11, 1, 'Launch');
select count(*) from lesson13.posts;

-- Worked example 2: join posts to authors
select p.title, a.name as author
from lesson13.posts p
join lesson13.authors a on a.id = p.author_id
order by p.id;

-- Worked example 3: rollback part of a transaction
begin;
savepoint before_edit;
update lesson13.posts set title = 'Temporary' where id = 10;
rollback to savepoint before_edit;
select title from lesson13.posts where id = 10;
commit;

-- Worked example 4: index and ownership predicate
create index if not exists lesson13_posts_author_idx on lesson13.posts(author_id);
select id from lesson13.posts
where author_id = 1 order by id;
