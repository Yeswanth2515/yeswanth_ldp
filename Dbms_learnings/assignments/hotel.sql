CREATE TABLE hotel (
    hotel_id INT PRIMARY KEY,
    hotel_name VARCHAR(100) NOT NULL,
    address VARCHAR(200),
    city VARCHAR(100),
    phone VARCHAR(15)
);


CREATE TABLE customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(15),
    customer_type VARCHAR(20) NOT NULL,
    hotel_id INT,

    FOREIGN KEY (hotel_id)
        REFERENCES hotel(hotel_id),

    CHECK (customer_type IN ('FIRST_TIME', 'LOYAL'))
);

