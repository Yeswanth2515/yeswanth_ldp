CREATE TABLE movie (
    movie_id INT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    release_year YEAR,
    genre VARCHAR(50),
    duration INT
);

CREATE TABLE actor (
    actor_id INT PRIMARY KEY,
    actor_name VARCHAR(100) NOT NULL,
    date_of_birth DATE,
    gender VARCHAR(20)
);

CREATE TABLE tv_series (
    series_id INT PRIMARY KEY,
    series_name VARCHAR(150) NOT NULL,
    release_year YEAR,
    genre VARCHAR(50),
    number_of_seasons INT
);

CREATE TABLE movie_actor (
    movie_id INT,
    actor_id INT,
    role_name VARCHAR(100),

    PRIMARY KEY (movie_id, actor_id),

    FOREIGN KEY (movie_id)
        REFERENCES movie(movie_id),

    FOREIGN KEY (actor_id)
        REFERENCES actor(actor_id)
);

CREATE TABLE series_actor (
    series_id INT,
    actor_id INT,
    role_name VARCHAR(100),

    PRIMARY KEY (series_id, actor_id),

    FOREIGN KEY (series_id)
        REFERENCES tv_series(series_id),

    FOREIGN KEY (actor_id)
        REFERENCES actor(actor_id)
);