# 👓 Centralized Lens Management System (CLMS)

A complete **database-driven web application** for managing optical shop operations — including shops, patients, prescriptions, lens details, and order tracking — built using **Flask (Python)** and **MySQL**.

---

## 🧠 Overview

The **Centralized Lens Management System (CLMS)** is designed to streamline the workflow of optical shops by integrating all key entities like patients, shops, lenses, prescriptions, and orders into one platform.  
It allows CRUD operations on all entities, automatically updates order status via triggers, and provides useful reports using SQL aggregates, joins, functions, and nested queries.

---

## 🚀 Tech Stack

| Component | Technology Used |
|------------|----------------|
| **Frontend** | HTML, CSS, Jinja2 (Flask Templates) |
| **Backend** | Python (Flask Framework) |
| **Database** | MySQL |
| **Version Control** | Git & GitHub |
| **Styling** | CSS (Custom + Table Views) |

---

## 🏗️ Project Structure

📦 dbms_project/
├── app.py # Flask app (routes, CRUD, joins, nested queries)
├── db.py # MySQL connection configuration
├── clms.sql # Database schema, inserts, triggers, procedures
├── templates/ # All HTML files
│ ├── index.html
│ ├── shops.html
│ ├── patients.html
│ ├── prescriptions.html
│ ├── lenses.html
│ ├── orders.html
│ ├── ordertracking.html
│ ├── reports.html
│ ├── topshops.html
│ └── add_/edit_*.html # CRUD form pages
├── static/
│ └── style.css # Page styling
└── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/nithin8407/CentralizedLensManagmentSystem.git
cd CentralizedLensManagmentSystem
2️⃣ Create a Virtual Environment
bash
Copy code
python -m venv venv
venv\Scripts\activate      # (Windows)
# OR
source venv/bin/activate   # (Mac/Linux)
3️⃣ Install Dependencies
bash
Copy code
pip install flask mysql-connector-python
4️⃣ Configure MySQL
Start MySQL Server.

Open MySQL Command Line or Workbench.

Run:

sql
Copy code
SOURCE C:/path/to/clms.sql;
(This creates all tables, triggers, and inserts sample data.)

5️⃣ Update db.py with your MySQL credentials:
python
Copy code
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="yourpassword",
        database="lensorder"
    )
6️⃣ Run the Flask App
bash
Copy code
python app.py
Then open:
👉 http://127.0.0.1:5000/

🧩 Features
🔹 Core Modules
Module	Features
Optical Shops	Add, view, update, and delete shop information.
Patients	Manage patient records with age, gender, and contact details.
Lenses	Store lens type, material, color, coating, and specifications.
Prescriptions	Link patients with eye test results.
Orders	Place and manage orders with status tracking and delivery dates.
Order Tracking	Automatically updated via Trigger and Flask logic.

🧮 Database Features
Type	Description
Trigger	Automatically updates order status in Orders when a new OrderTracking entry is inserted.
Stored Procedure	GetPatientOrderSummary() → Retrieves full order info for a given patient.
Function	GetOrderDeliveryDays() → Returns days between order and delivery.
Joins	Used in Orders and Reports for combining multiple entities.
Nested Queries	Used in /topshops route to find top 3 most active shops.
Aggregate Functions	COUNT, AVG used in Reports to summarize shop performance.

📊 Reports & Analytics
Shop Report:
Displays total orders and average delivery time per shop.
(Uses COUNT, AVG, and GROUP BY)

Top 3 Shops (Nested Query):
Fetches top-performing shops by comparing order counts with the average.

⚡ Example Trigger
sql
Copy code
CREATE TRIGGER update_order_status_after_tracking
AFTER INSERT ON OrderTracking
FOR EACH ROW
BEGIN
    UPDATE Orders
    SET Status = NEW.Status
    WHERE OrderID = NEW.OrderID;
END;
🧠 Example Stored Procedure
sql
Copy code
CREATE PROCEDURE GetPatientOrderSummary(IN p_patientID INT)
BEGIN
    SELECT 
        p.Name AS PatientName, o.OrderID, s.ShopName, l.LensType,
        o.OrderDate, o.DeliveryDate, o.Status AS OrderStatus
    FROM Orders o
    INNER JOIN Prescription pr ON o.PrescriptionID = pr.PrescriptionID
    INNER JOIN Patient p ON pr.PatientID = p.PatientID
    INNER JOIN OpticalShop s ON o.ShopID = s.ShopID
    INNER JOIN Lens l ON o.LensID = l.LensID
    WHERE p.PatientID = p_patientID;
END;
🎨 UI Highlights
Clean HTML structure with linked CSS (static/style.css)

Modern table layouts for all entities

Buttons for CRUD operations (Add / Edit / Delete)

Consistent navigation and “Back” links

Professional headings and table designs

🧑‍💻 Authors
👨‍💻 Nithin
👨‍💻 Vasu Kolluri

🎓 Developed as part of DBMS Mini Project (UE23CS351A)

📸 Future Enhancements
Add login system for admin/staff

Generate downloadable reports (PDF/CSV)

Improve UI with Bootstrap or Tailwind CSS

Deploy using Render / Railway / Flask on Cloud

🏁 License
This project is developed for academic and learning purposes.
Feel free to fork, modify, and reuse it with attribution.

⭐ If you found this useful, give the repo a star!

yaml
Copy code

---

Would you like me to add screenshots placeholders and Markdown links (like `[![Screenshot](img1.png)]()`) so your README looks richer on GitHub?  
It’ll make it stand out visually for presentation or viva.





You said:
Would you like me to give you a ready-to-copy README.md for your project (with screenshots, features, SQL info, and setup steps)?
That’ll make your GitHub project look professional for your review.



ChatGPT said:
Absolutely ✅ — here’s a ready-to-copy professional README.md for your project — including everything you’ll need for a college review, viva, or GitHub showcase, with space for screenshots and explanations of your SQL features, triggers, and GUI.

markdown
Copy code
# 👓 Centralized Lens Management System (CLMS)

A complete **Flask + MySQL web application** designed to manage optical shop operations efficiently.  
It integrates **shops, patients, lenses, prescriptions, orders, and tracking** — providing CRUD operations, automatic status updates, reports, and analytics.

---

## 🧭 Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Database Features](#database-features)
- [System Modules](#system-modules)
- [Screenshots](#screenshots)
- [Setup Instructions](#setup-instructions)
- [Key SQL Implementations](#key-sql-implementations)
- [Reports and Analytics](#reports-and-analytics)
- [Future Enhancements](#future-enhancements)
- [Authors](#authors)

---

## 🧠 Overview

The **Centralized Lens Management System (CLMS)** digitizes the workflow of optical stores by combining database management and a GUI in one place.  
It supports data consistency using triggers and provides analytics through SQL joins, nested queries, and aggregate functions.

👨‍⚕️ Use Cases:
- Manage multiple optical shops and their details.  
- Maintain patient records and prescriptions.  
- Place and track lens orders with real-time updates.  
- Generate summary and performance reports.

---

## ⚙️ Tech Stack

| Layer | Technology |
|--------|-------------|
| **Frontend** | HTML, CSS, Jinja2 Templates |
| **Backend** | Python (Flask Framework) |
| **Database** | MySQL |
| **Version Control** | Git & GitHub |
| **Server Environment** | Flask Development Server |

---

## 🧩 System Modules

| Module | Description | Features |
|---------|-------------|-----------|
| 🏪 **Optical Shops** | Manage optical stores | Add, view, edit, delete shop info |
| 👤 **Patients** | Maintain patient records | Name, age, gender, contact |
| 👓 **Lenses** | Store details of lens types | Type, material, color, coating, specifications |
| 📋 **Prescriptions** | Maintain prescriptions linked to patients | Add/edit prescriptions with spherical & cylindrical values |
| 📦 **Orders** | Place orders with shop, lens & prescription details | Auto-updates tracking on status change |
| 🚚 **Order Tracking** | Track order progress | Trigger automatically updates order status |
| 📊 **Reports** | Generate shop performance summaries | Uses aggregates & nested queries |

---

## 🖼️ Screenshots

📌 **Dashboard**
![Dashboard](screenshots/dashboard.png)

📌 **Orders Page**
![Orders](screenshots/orders.png)

📌 **Reports Page**
![Reports](screenshots/reports.png)

📌 **Add Order Form**
![Add Order](screenshots/add_order.png)

📌 **Order Tracking**
![Tracking](screenshots/tracking.png)

_(You can capture actual screenshots from your local app and place them in a `/screenshots/` folder.)_

---

## 🛠️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone https://github.com/nithin8407/CentralizedLensManagmentSystem.git
cd CentralizedLensManagmentSystem
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
venv\Scripts\activate     # Windows
# OR
source venv/bin/activate  # Mac/Linux
3️⃣ Install Dependencies
bash
Copy code
pip install flask mysql-connector-python
4️⃣ Set up MySQL Database
Open MySQL Command Line or Workbench.

Run:

sql
Copy code
SOURCE C:/path/to/clms.sql;
Verify:

sql
Copy code
USE lensorder;
SHOW TABLES;
5️⃣ Update db.py Configuration
python
Copy code
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="yourpassword",
        database="lensorder"
    )
6️⃣ Run the Application
bash
Copy code
python app.py
Then open your browser and visit:
👉 http://127.0.0.1:5000

🧮 Database Features
Feature	Description
Trigger	Updates Orders.Status automatically when a new tracking record is inserted
Stored Procedure	GetPatientOrderSummary() retrieves full order info for any patient
Function	GetOrderDeliveryDays() calculates delivery time difference
Nested Query	Finds top 3 shops with above-average orders
Joins	Combines Patients, Shops, Lenses, and Orders in reports
Aggregates	COUNT, AVG, and GROUP BY used in Reports and Top Shops

💾 Key SQL Implementations
🧩 Trigger (Auto Update Order Status)
sql
Copy code
CREATE TRIGGER update_order_status_after_tracking
AFTER INSERT ON OrderTracking
FOR EACH ROW
BEGIN
    UPDATE Orders
    SET Status = NEW.Status
    WHERE OrderID = NEW.OrderID;
END;
🧩 Stored Procedure
sql
Copy code
CREATE PROCEDURE GetPatientOrderSummary(IN p_patientID INT)
BEGIN
    SELECT 
        p.Name AS PatientName,
        o.OrderID, s.ShopName, l.LensType,
        o.OrderDate, o.DeliveryDate, o.Status AS OrderStatus
    FROM Orders o
    INNER JOIN Prescription pr ON o.PrescriptionID = pr.PrescriptionID
    INNER JOIN Patient p ON pr.PatientID = p.PatientID
    INNER JOIN OpticalShop s ON o.ShopID = s.ShopID
    INNER JOIN Lens l ON o.LensID = l.LensID
    WHERE p.PatientID = p_patientID;
END;
🧩 Function
sql
Copy code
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
END;
📊 Reports and Analytics
1️⃣ Shop Performance Report
Query:

sql
Copy code
SELECT s.ShopName,
       COUNT(o.OrderID) AS TotalOrders,
       AVG(DATEDIFF(o.DeliveryDate, o.OrderDate)) AS AvgDeliveryDays
FROM OpticalShop s
LEFT JOIN Orders o ON s.ShopID = o.ShopID
GROUP BY s.ShopName
ORDER BY TotalOrders DESC;
2️⃣ Top 3 Most Active Shops (Nested Query)
Query:

sql
Copy code
SELECT ShopName, City, State, TotalOrders
FROM (
    SELECT s.ShopName, s.City, s.State, COUNT(o.OrderID) AS TotalOrders
    FROM OpticalShop s
    LEFT JOIN Orders o ON s.ShopID = o.ShopID
    GROUP BY s.ShopID
) AS ShopOrderCount
WHERE TotalOrders >= (
    SELECT AVG(OrderCount)
    FROM (
        SELECT COUNT(OrderID) AS OrderCount
        FROM Orders
        GROUP BY ShopID
    ) AS AvgShopOrders
)
ORDER BY TotalOrders DESC
LIMIT 3;
🧑‍💻 Authors
Name	Role
Nithin	Backend & Database Integration
nithin Frontend Design & Database Logic

🎓 Developed as part of DBMS Mini Project (UE23CS351A)

🔮 Future Enhancements
Add user authentication for admin and staff.

Generate downloadable PDF reports.

Enhance UI with Bootstrap/Tailwind CSS.

Cloud deploy using Render or Railway.

Add analytics dashboard (charts for order trends).

🏁 License
This project is developed for academic and educational purposes.
Feel free to fork, modify, and use with proper credit.
