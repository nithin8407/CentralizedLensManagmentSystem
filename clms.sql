-- Drop and recreate database
DROP DATABASE IF EXISTS lensorder;
CREATE DATABASE lensorder;
USE lensorder;

-- TABLES
CREATE TABLE OpticalShop (
    ShopID INT PRIMARY KEY,
    ShopName VARCHAR(100),
    ContactNo VARCHAR(15),
    Address1 VARCHAR(100),
    Address2 VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50),
    email VARCHAR(100)
);

CREATE TABLE Patient (
    PatientID INT PRIMARY KEY,
    Name VARCHAR(100),
    Age INT,
    Gender VARCHAR(10),
    ContactNo VARCHAR(100)
);

CREATE TABLE Lens (
    LensID INT PRIMARY KEY,
    LensType VARCHAR(20),
    Material VARCHAR(20),
    Colour VARCHAR(20),
    Coating VARCHAR(20),
    OtherSpec VARCHAR(200)
);

CREATE TABLE Prescription (
    PrescriptionID INT PRIMARY KEY,
    PatientID INT,
    Spherical_Left DECIMAL(5,2),
    Spherical_Right DECIMAL(5,2),
    Cylindrical_Left DECIMAL(5,2),
    Cylindrical_Right DECIMAL(5,2),
    Addition DECIMAL(5,2),
    PrescriptionDate DATE,
    AxisLeft INT,
    AxisRight INT,
    OtherNotes VARCHAR(200),
    FOREIGN KEY (PatientID) REFERENCES Patient(PatientID)
);

CREATE TABLE Orders (
    OrderID INT PRIMARY KEY,
    PrescriptionID INT,
    ShopID INT,
    LensID INT,
    OrderDate DATE,
    DeliveryDate DATE,
    Status VARCHAR(50),
    FOREIGN KEY (PrescriptionID) REFERENCES Prescription(PrescriptionID),
    FOREIGN KEY (ShopID) REFERENCES OpticalShop(ShopID),
    FOREIGN KEY (LensID) REFERENCES Lens(LensID)
);

CREATE TABLE OrderTracking (
    TrackingID INT PRIMARY KEY,
    OrderID INT,
    UpdatedDate DATE,
    Status VARCHAR(50),
    UpdatedBy VARCHAR(100),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID)
);

-- INSERT DATA
INSERT INTO OpticalShop VALUES
(1, 'Vision Care', '9876543210', '123 MG Road', 'Near City Mall', 'Bangalore', 'Karnataka', 'contact@visioncare.com'),
(2, 'EyeWorld', '9123456780', '45 Church Street', '2nd Floor', 'Bangalore', 'Karnataka', 'info@eyeworld.com');

INSERT INTO Patient VALUES
(1, 'Ravi Kumar', 28, 'Male', '9988776655'),
(2, 'Anita Sharma', 35, 'Female', '9876543210');

INSERT INTO Lens VALUES
(1, 'Single Vision', 'Polycarbonate', 'Clear', 'Anti-Glare', 'Lightweight lens'),
(2, 'Bifocal', 'CR-39', 'Grey', 'UV Protection', 'Suitable for office use');

INSERT INTO Prescription VALUES
(1, 1, -1.25, -1.00, -0.50, -0.25, 1.00, '2025-09-15', 180, 175, 'Use for reading and computer'),
(2, 2, -2.00, -1.75, -0.75, -0.50, 1.50, '2025-09-20', 170, 160, 'Prefer anti-glare coating');

INSERT INTO Orders VALUES
(1, 1, 1, 1, '2025-09-16', '2025-09-20', 'Processing'),
(2, 2, 2, 2, '2025-09-21', '2025-09-25', 'Pending');

INSERT INTO OrderTracking VALUES
(1, 1, '2025-09-17', 'Processing', 'Staff A'),
(2, 2, '2025-09-22', 'Pending', 'Staff B'),
(3, 1, '2025-09-17', 'Completed', 'Staff X');

-- TRIGGER
DELIMITER $$
CREATE TRIGGER update_order_status_after_tracking
AFTER INSERT ON OrderTracking
FOR EACH ROW
BEGIN
    UPDATE Orders
    SET Status = NEW.Status
    WHERE OrderID = NEW.OrderID;
END$$
DELIMITER ;

-- PROCEDURE
DELIMITER $$
CREATE PROCEDURE GetPatientOrderSummary(IN p_patientID INT)
BEGIN
    SELECT 
        p.Name AS PatientName,
        o.OrderID,
        s.ShopName,
        l.LensType,
        o.OrderDate,
        o.DeliveryDate,
        o.Status AS OrderStatus,
        pr.Spherical_Left,
        pr.Spherical_Right,
        pr.Cylindrical_Left,
        pr.Cylindrical_Right,
        pr.Addition
    FROM Orders o
    INNER JOIN Prescription pr ON o.PrescriptionID = pr.PrescriptionID
    INNER JOIN Patient p ON pr.PatientID = p.PatientID
    INNER JOIN OpticalShop s ON o.ShopID = s.ShopID
    INNER JOIN Lens l ON o.LensID = l.LensID
    WHERE p.PatientID = p_patientID;
END$$
DELIMITER ;

-- FUNCTION
DELIMITER $$
CREATE FUNCTION GetOrderDeliveryDays(p_OrderID INT)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE days_diff INT;
    SELECT DATEDIFF(DeliveryDate, OrderDate)
    INTO days_diff
    FROM Orders
    WHERE OrderID = p_OrderID;
    RETURN days_diff;
END$$
DELIMITER ;
