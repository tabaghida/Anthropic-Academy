create table if not exists stock (
    id       integer generated always as identity primary key,
    part     text not null unique,
    quantity integer not null check (quantity >= 0)
);

insert into stock (part, quantity) values
    ('brake pads', 2),
    ('chain', 0),
    ('tyre', 5)
on conflict (part) do nothing;