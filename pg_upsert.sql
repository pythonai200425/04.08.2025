---------- upsert

CREATE TABLE books (
    book_id INT PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year_published INT
);

INSERT INTO books (book_id, title, author, year_published) VALUES
(1, 'The Hobbit', 'J.R.R. Tolkien', 1937),
(2, '1984', 'George Orwell', 1949),
(3, 'To Kill a Mockingbird', 'Harper Lee', 1960);

drop procedure upsert_book;

CREATE OR REPLACE PROCEDURE upsert_book(
    p_book_id INT,
    p_title TEXT,
    p_author TEXT,
    p_year INT
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO books (book_id, title, author, year_published)
    VALUES (p_book_id, p_title, p_author, p_year)
	ON CONFLICT (book_id)
	DO UPDATE SET
		title =  EXCLUDED.title,
        author = EXCLUDED.author,
        year_published = EXCLUDED. year_published;
end;
$$;
-- dic1['name'] = 'danny'

CALL upsert_book(2, 'Nineteen Eighty-Four', 'George Orwell', 1949);
CALL upsert_book(5, 'The Silent Patient', 'Alex Michaelides', 2019);

-- ==============================
-- targil:
CREATE TABLE public_users (
    user_id SERIAL PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    age INT
);

-- write procedure upsert_public_user
--CREATE OR REPLACE PROCEDURE upsert_public_user(
--    p_email TEXT,
--    p_name TEXT,
--    p_age INT
--)

INSERT INTO public_users (email, name, age) VALUES
('alice@example.com', 'Alice', 30),
('bob@example.com', 'Bob', 25);

-- Updates Bob's name and age (same email)
CALL upsert_public_user('bob@example.com', 'Robert', 26);

-- Inserts a new user
CALL upsert_public_user('charlie@example.com', 'Charlie', 40);
