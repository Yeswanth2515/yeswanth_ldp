USE dbms_practice;

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    age INT,
    department VARCHAR(50),
    email VARCHAR(100) UNIQUE
);

DESCRIBE students;

INSERT INTO students
(student_id, name, age, department, email)
VALUES
(1, 'Ravi', 21, 'CSE', 'ravi@gmail.com'),
(2, 'Priya', 22, 'ECE', 'priya@gmail.com'),
(3, 'Arun', 20, 'CSE', 'arun@gmail.com'),
(4, 'Kiran', 23, 'EEE', 'kiran@gmail.com'),
(5, 'Sneha', 21, 'CSE', 'sneha@gmail.com'),
(6, 'Rahul', 24, 'MECH', 'rahul@gmail.com');

SELECT * FROM students;

SELECT name,department from students;

select * from students where department="CSE";
select * from students where age>21;

UPDATE students
SET age = 22
WHERE student_id = 1;

update students set name="Yeswanth" where student_id=1;

delete from students where name="Rahul";

alter table students add college VARCHAR(4);

update students set college="SRKR" where department="CSE";
update students set college="MVSR" where department!="CSE";

alter table students rename column college to address;

alter table students drop column address;

select * from students where department="CSE" and age=22;

select * from students where department="CSE" or department="ECE";

select * from students where department in ("CSE","ECE","EEE");

select * from students where age between 20 AND 22;

select * from students where name like "Y%";

select * from students where name like "_ri%";

SELECT DISTINCT department
FROM students;

SELECT *
FROM students
ORDER BY age limit 3;

CREATE TABLE courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(50) NOT NULL,
    credits INT
);

INSERT INTO courses
(course_id, course_name, credits)
VALUES
(101, 'Java', 4),
(102, 'DBMS', 4),
(103, 'Python', 3),
(104, 'React', 3);

SELECT * FROM courses;

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id),

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
);


INSERT INTO enrollments
(enrollment_id, student_id, course_id)
VALUES
(1, 1, 101),
(2, 1, 102),
(3, 1, 103),
(4, 2, 101),
(5, 2, 104),
(6, 3, 102),
(7, 3, 103),
(8, 4, 104);

Insert into courses(course_id,course_name) values(105,"zemoso");


SELECT name FROM students
WHERE department = 'CSE'

UNION

SELECT name FROM students
WHERE age >= 21;

SELECT name FROM students
WHERE department = 'CSE'

UNION ALL

SELECT name FROM students
WHERE age >= 21;


SELECT student_id, name
FROM students
WHERE department = 'CSE'
INTERSECT
SELECT student_id, name
FROM students
WHERE age > 21;


SELECT student_id, name
FROM students
EXCEPT
SELECT student_id, name
FROM students
WHERE department = 'CSE';

SELECT student_id, name
FROM students
WHERE department = 'CSE'

INTERSECT

SELECT student_id, name
FROM students
WHERE age > 21;

ALTER TABLE students
ADD salary DECIMAL(10,2),
ADD dob DATE;
UPDATE students
SET
    salary = 25000,
    dob = '2004-05-15'
WHERE student_id = 1;
UPDATE students
SET
    salary = 30000,
    dob = '2003-08-20'
WHERE student_id = 2;

UPDATE students
SET
    salary = 22000,
    dob = '2005-01-10'
WHERE student_id = 3;

UPDATE students
SET
    salary = 28000,
    dob = '2003-11-25'
WHERE student_id = 4;

UPDATE students
SET
    salary = 26000,
    dob = '2004-03-18'
WHERE student_id = 5;

SELECT name, UPPER(name) AS uppercase_name
FROM students;

SELECT name, LOWER(name) AS lowercase_name
FROM students;

SELECT
    CONCAT(name, ' - ', department) AS student_info
FROM students;

SELECT
    name,
    LENGTH(name) AS name_length
FROM students;

SELECT
    name,
    SUBSTRING(name, 1, 2) AS short_name
FROM students;

SELECT
    REPLACE(department, 'Computer Science', 'CSE') AS department
FROM students;

SELECT CURRENT_DATE();
SELECT CURRENT_TIMESTAMP();

select name , year(dob) as birth_year from students;

select name,DATEDIFF(CURRENT_DATE(),dob) as age_in_days from students;

select dob,DATE_ADD(dob,INTERVAL 1 Year) as year_later from students;

select dob,DATE_SUB(dob,INTERVAL 1 Year) as year_before from students;

select upper(CONCAT(name,'-',department)) as details from students;

select count(*),department from students GROUP BY department;

select sum(salary) from students ;

select min(salary) from students;

select max(salary) from students;

select department,count(*) as number from students where age>20 GROUP BY department having number>1;

select s.name,count(e.course_id) as course_count from students s join enrollments e on s.student_id=e.student_id GROUP BY e.student_id ;


SELECT
    students.name,
    enrollments.course_id
FROM students
INNER JOIN enrollments
    ON students.student_id = enrollments.student_id;


select s.name,c.course_name from students s inner join enrollments e on s.student_id=e.student_id inner join courses c on e.course_id=c.course_id;

select s.name,c.course_name from students s inner join enrollments e on s.student_id=e.student_id inner join courses c on e.course_id=c.course_id where s.name="Yeswanth" ORDER BY c.course_name desc;

select s.name,e.course_id from students s left join enrollments e on s.student_id=e.student_id;

select s.name,e.course_id from students s right join enrollments e on s.student_id=e.student_id;

select * from students cross join courses;
select *from students where salary<(select avg(salary) from students);

select * from students where age=(select max(age) from students);

select * from students s where salary >(select avg(s2.salary) from students s2 where s2.department=s.department );

select * from students order by salary desc limit 1 offset 1;

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(50),
    manager_id INT
);

INSERT INTO employees
(employee_id, employee_name, manager_id)
VALUES
(1, 'Ravi', NULL),
(2, 'Priya', 1),
(3, 'Arun', 1),
(4, 'Kiran', 2),
(5, 'Sneha', 2);

select e.employee_name as emp_name , m.employee_name as manager_name from employees e left join employees m on e.manager_id=m.employee_id;

select e.employee_name from employees e join employees m on e.manager_id=m.employee_id where m.employee_name="Ravi";

select * from students;

update students set email="yeswanth@gmail.com" where name="Yeswanth";

select employee_name , COALESCE(manager_id,"no manager") from employees;

CREATE VIEW student_basic_info AS
SELECT
    student_id,
    name,
    department
FROM students;

select * from student_basic_info;

CREATE VIEW student_courses AS
SELECT
    s.name,
    c.course_name
FROM students s
JOIN enrollments e
    ON s.student_id = e.student_id
JOIN courses c
    ON e.course_id = c.course_id;

select * from student_courses;

CREATE OR REPLACE VIEW student_basic_info AS
SELECT
    student_id,
    name,
    department,
    age
FROM students;

select * from students;

SELECT *
FROM students s
WHERE EXISTS (
    SELECT 1
    FROM enrollments e
    WHERE e.student_id = s.student_id
);

select * from students;
///////////////////////////////////TRANSACTIONS//////////////////////////
start TRANSACTION;

update students set salary=salary+1000 where student_id=1;
COMMIT;
ROLLBACK;

START TRANSACTION;

UPDATE students
SET salary = salary + 1000
WHERE student_id = 1;

SAVEPOINT salary_update;

UPDATE students
SET salary = salary + 2000
WHERE student_id = 2;

ROLLBACK TO SAVEPOINT salary_update;
/////////////////////////////////////////////////ACID PROPERTIES/////////////////
CREATE TABLE accounts (
    account_id INT PRIMARY KEY,
    account_holder VARCHAR(50),
    balance DECIMAL(10,2)
);

INSERT INTO accounts
(account_id, account_holder, balance)
VALUES
(1, 'Ravi', 5000),
(2, 'Priya', 3000);
/////////////////////////////////////////////////ATOMICITY///////////////////
START TRANSACTION;

UPDATE accounts set balance=balance-1000 where account_id=1;
UPDATE accounts set balance=balance+1000 where account_id=2;

COMMIT;
//////////////////////////////////////////////CONSISTNECY/////////////////

CREATE TABLE bank_accounts (
    account_id INT PRIMARY KEY,
    account_holder VARCHAR(50),
    balance DECIMAL(10,2) CHECK (balance >= 0)
);

INSERT INTO bank_accounts
VALUES
(1, 'Ravi', 5000),
(2, 'Priya', 3000);

UPDATE bank_accounts
SET balance = -1000
WHERE account_id = 1;

drop table employees;

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(50),
    salary DECIMAL(10,2)
);
INSERT INTO employees
VALUES
(1, 'Ravi', 50000),
(2, 'Priya', 60000);

SELECT *
FROM employees;

CREATE TABLE salary_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    old_salary DECIMAL(10,2),
    new_salary DECIMAL(10,2),
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER//

CREATE TRIGGER salary_update_trigger
AFTER UPDATE 
ON EMPLOYEES
FOR EACH ROW 
BEGIN
    INSERT INTO salary_history
    (employee_id,old_salary,new_salary)
    VALUES
    (OLD.employee_id,OLD.salary,NEW.salary);
END//
DELIMITER;

UPDATE employees
SET salary = 55000
WHERE employee_id = 2;


CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    price DECIMAL(10,2)
);

DELIMITER //

CREATE TRIGGER check_product_price
BEFORE INSERT
ON products
FOR EACH ROW
BEGIN
    IF NEW.price < 0 THEN
        SET NEW.price = 0;
    END IF;
END //

DELIMITER ;

INSERT INTO products
VALUES (2, 'Laptop', -500);



DELIMITER //

CREATE TRIGGER prevent_high_salary_delete
BEFORE DELETE
ON employees
FOR EACH ROW
BEGIN
    IF OLD.salary > 50000 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Cannot delete employee with salary above 50000';
    END IF;
END //

DELIMITER ;

DELETE FROM employees
WHERE employee_id = 2;


show triggers;

show create trigger salary_update_trigger;


DELIMITER //
/////////////////////////////////////////////////////////////STORED PROCEDURE///////////////////////////////////
CREATE PROCEDURE get_all_employees()
BEGIN
    SELECT *
    FROM employees;
END //

DELIMITER ;

call get_all_employees();

////////////////////////////////////////////////////////////////////IN///////////////////////////////
DELIMITER //

CREATE PROCEDURE get_coursename_by_course_id(
    IN id INT
)
BEGIN
    SELECT *
    FROM courses
    WHERE course_id = id;
END //

DELIMITER ;
CALL get_coursename_by_course_id(101);
///////////////////////////////////////////////////////////////////OUT////////////////////////////
DELIMITER //

CREATE PROCEDURE employee_count(
    OUT total INT
)
BEGIN
    SELECT COUNT(*)
    INTO total
    FROM employees;
END //

DELIMITER ;

CALL employee_count(@total);

///////////////////////////////////////////////////////////////////////////INOUT////////////////////////////
DELIMITER //

CREATE PROCEDURE increase_value(
    INOUT value INT
)
BEGIN
    SET value = value + 10;
END //

DELIMITER ;

SET @num = 50;

CALL increase_value(@num);

SELECT @num;

DROP PROCEDURE get_coursename_by_course_id;
SHOW PROCEDURE STATUS;

use dbms_practice;

Explain
select * from students where name="Yeswanth";
/////////////////////////////////////////////////////////////////////////////////indexing on sql//////////////////
use sakila;
Explain
select * from actor limit 5;

SHOW INDEX FROM customer;

EXPLAIN
SELECT *
FROM customer
WHERE last_name = 'SMITH';


EXPLAIN
SELECT *
FROM customer
WHERE first_name = 'MARY';

create index idx_first_name on customer(first_name);

EXPLAIN
SELECT *
FROM customer
WHERE first_name = 'MARY';

SHOW INDEX FROM film;

EXPLAIN
SELECT *
FROM film
WHERE description LIKE '%action%';

CREATE INDEX idx_film_description
ON film(description(100));