CREATE TABLE customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(15),
    address VARCHAR(200)
);
CREATE TABLE branch (
    branch_id INT PRIMARY KEY,
    branch_name VARCHAR(100) NOT NULL,
    branch_address VARCHAR(200),
    city VARCHAR(100)
);
CREATE TABLE account (
    account_id INT PRIMARY KEY,
    account_number VARCHAR(30) UNIQUE NOT NULL,
    account_type VARCHAR(20) NOT NULL,
    balance DECIMAL(15,2) DEFAULT 0,
    branch_id INT NOT NULL,

    FOREIGN KEY (branch_id)
        REFERENCES branch(branch_id)
);
CREATE TABLE customer_account (
    customer_id INT,
    account_id INT,

    PRIMARY KEY (customer_id, account_id),

    FOREIGN KEY (customer_id)
        REFERENCES customer(customer_id),

    FOREIGN KEY (account_id)
        REFERENCES account(account_id)
);