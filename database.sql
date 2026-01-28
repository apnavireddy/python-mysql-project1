use appu;
CREATE TABLE fruits (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    sellprice FLOAT NOT NULL,
    costprice FLOAT NOT NULL,
    quantity INT NOT NULL
);
CREATE TABLE sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fruit_id INT,
    qty INT,
    sellprice FLOAT,
    costprice FLOAT,
    saledate DATE,

    FOREIGN KEY (fruit_id)
    REFERENCES fruits(id)
);
INSERT INTO fruits (id, name, sellprice, costprice, quantity) VALUES
(1, 'Apple', 120, 80, 50),
(2, 'Banana', 40, 20, 120),
(3, 'Orange', 60, 35, 90),
(4, 'Mango', 150, 100, 40),
(5, 'Grapes', 90, 60, 70),
(6, 'Pineapple', 110, 75, 30),
(7, 'Papaya', 50, 30, 60),
(8, 'Watermelon', 45, 25, 55),
(9, 'Guava', 70, 45, 65),
(10, 'Strawberry', 200, 150, 25);
SELECT * FROM fruits;
CREATE TABLE owner (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(50) NOT NULL
);

insert into owner values("appu",'1234');
ALTER TABLE sales ADD phone VARCHAR(15);