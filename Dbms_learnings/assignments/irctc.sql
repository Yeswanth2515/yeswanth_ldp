CREATE TABLE customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    email VARCHAR(100)
);

CREATE TABLE train (
    train_id INT PRIMARY KEY,
    train_name VARCHAR(100) NOT NULL,
    source VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    departure_time DATETIME NOT NULL,
    arrival_time DATETIME NOT NULL
);

CREATE TABLE ticket (
    ticket_id INT PRIMARY KEY,
    ticket_type VARCHAR(20) NOT NULL,
    booking_date DATETIME NOT NULL,
    customer_id INT NOT NULL,
    train_id INT,

    FOREIGN KEY (customer_id)
        REFERENCES customer(customer_id),

    FOREIGN KEY (train_id)
        REFERENCES train(train_id)

    CHECK (
        (ticket_type = 'RESERVED' AND train_id IS NOT NULL)
        OR
        (ticket_type = 'UNRESERVED' AND train_id IS NULL)
    )
);

