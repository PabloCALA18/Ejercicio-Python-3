-- 1. Crear tbla 
USE test;

CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY,
    Name VARCHAR(100),
    Email VARCHAR(150)
);

-- 2. Crear tabla de órdenes
CREATE TABLE Orders (
    OrderID INT PRIMARY KEY,
    OrderDate DATE,
    CustomerID INT,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

-- 3. Crear tabla con restricciones
CREATE TABLE Customers2 (
    CustomerID INT PRIMARY KEY,
    Email VARCHAR(150) UNIQUE,
    Country VARCHAR(50) DEFAULT 'Argentina'
);

-- 4. Crear tabla con CHECK
CREATE TABLE Orders2 (
    OrderID INT PRIMARY KEY,
    Amount DECIMAL(10,2),
    CHECK (Amount > 0)
);

-- 5. Crear tabla con clave foránea
CREATE TABLE Orders3 (
    OrderID INT PRIMARY KEY,
    CustomerID INT,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

-- 6. Crear tabla con NOT NULL
CREATE TABLE Customers3 (
    CustomerID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(150) NOT NULL
);
-- 7. Agregar columna
ALTER TABLE Customers
ADD Phone VARCHAR(15);

-- 8. Modificar tipo de dato
ALTER TABLE Customers
ALTER COLUMN Phone VARCHAR(20);  -- SQL Server

-- (En MySQL sería:)
-- ALTER TABLE Customers MODIFY Phone VARCHAR(20);

-- 9. Agregar restricción UNIQUE
ALTER TABLE Customers
ADD CONSTRAINT UQ_Customers_Phone UNIQUE (Phone);

-- 10. Agregar columna con valor por defecto
ALTER TABLE Customers
ADD Status VARCHAR(20) DEFAULT 'Active';

-- 11. Renombrar columna
-- SQL Server:
EXEC sp_rename 'Customers.Name', 'FullName', 'COLUMN';

-- MySQL:
-- ALTER TABLE Customers CHANGE Name FullName VARCHAR(100);

-- 12. Eliminar columna
ALTER TABLE Customers
DROP COLUMN Status;

-- 13. Agregar clave foránea después de creada
ALTER TABLE Orders
ADD CONSTRAINT FK_Orders_Customers
FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID);

-- 14. Cambiar nombre de tabla
-- SQL Server:
EXEC sp_rename 'Orders', 'CustomerOrders';

-- MySQL:
-- RENAME TABLE Orders TO CustomerOrders;
-- 15. Eliminar tabla
DROP TABLE CustomerOrders;

-- 16. Eliminar restricción UNIQUE
-- SQL Server:
ALTER TABLE Customers
DROP CONSTRAINT UQ_Customers_Email;

-- MySQL:
-- ALTER TABLE Customers DROP INDEX Email;