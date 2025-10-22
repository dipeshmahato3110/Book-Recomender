-- Genres
INSERT INTO genres (name) VALUES
('Fantasy'),('Sci-Fi'),('Mystery'),('Romance'),('Nonfiction')
ON DUPLICATE KEY UPDATE name = name;

-- Books
INSERT INTO books (id, title, author, publish_year, avg_rating, total_ratings) VALUES
(1,'The Lost Realm','A. Writer',2018,4.5,120),
(2,'Spacebound','Sci Author',2020,4.2,90),
(3,'The Quiet Case','Detective X',2015,4.6,75),
(4,'Love in Town','Romance Author',2019,3.9,40),
(5,'Data Driven','Tech Guru',2021,4.7,200)
ON DUPLICATE KEY UPDATE title=VALUES(title);

-- Book genres
INSERT INTO book_genres (book_id, genre_id) VALUES
(1,1),(2,2),(3,3),(4,4),(5,5)
ON DUPLICATE KEY UPDATE book_id = book_id;

-- Users
INSERT INTO users (id, username, email) VALUES
(1,'alice','alice@example.com'),
(2,'bob','bob@example.com'),
(3,'charlie','charlie@example.com')
ON DUPLICATE KEY UPDATE username = VALUES(username);

-- user_books (history + ratings)
INSERT INTO user_books (user_id, book_id, status, started_at, finished_at, rating) VALUES
(1,1,'completed','2023-01-01','2023-01-12',5),
(1,2,'completed','2023-02-01','2023-02-10',4),
(2,1,'completed','2023-03-01','2023-03-15',4),
(2,3,'completed','2023-04-01','2023-04-05',5),
(3,4,'completed','2023-05-01','2023-05-12',3),
(3,2,'completed','2023-06-01','2023-06-10',5)
ON DUPLICATE KEY UPDATE user_id = user_id;
