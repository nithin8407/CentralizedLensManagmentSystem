from flask import Flask, render_template, request, redirect, url_for
from db import get_connection
import mysql.connector

app = Flask(__name__)

# ---------------- Home ----------------
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- SHOPS (CRUD) ----------------
@app.route('/shops')
def shops():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM OpticalShop ORDER BY ShopID")
    shops = cursor.fetchall()
    print("DEBUG SHOPS:", shops)
    conn.close()
    return render_template('shops.html', shops=shops)

@app.route('/shops/add', methods=['GET','POST'])
def add_shop():
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        addr1 = request.form['addr1']
        addr2 = request.form['addr2']
        city = request.form['city']
        state = request.form['state']
        email = request.form['email']
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO OpticalShop (ShopName, ContactNo, Address1, Address2, City, State, Email)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,(name,contact,addr1,addr2,city,state,email))
        conn.commit()
        conn.close()
        return redirect(url_for('shops'))
    return render_template('add_shop.html')

@app.route('/shops/edit/<int:id>', methods=['GET','POST'])
def edit_shop(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        cursor.execute("""
            UPDATE OpticalShop
            SET ShopName=%s, ContactNo=%s, Address1=%s, Address2=%s, City=%s, State=%s, Email=%s
            WHERE ShopID=%s
        """, (request.form['name'], request.form['contact'], request.form['addr1'], request.form['addr2'],
              request.form['city'], request.form['state'], request.form['email'], id))
        conn.commit()
        conn.close()
        return redirect(url_for('shops'))
    cursor.execute("SELECT * FROM OpticalShop WHERE ShopID=%s", (id,))
    shop = cursor.fetchone()
    conn.close()
    return render_template('edit_shop.html', shop=shop)

@app.route('/shops/delete/<int:id>')
def delete_shop(id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM OpticalShop WHERE ShopID=%s", (id,))
        conn.commit()
        conn.close()
        return redirect(url_for('shops'))
    except mysql.connector.IntegrityError as e:
        return f"Cannot delete shop {id} — it is referenced by other records. Error: {e}"

# ---------------- PATIENTS (CRUD) ----------------
@app.route('/patients')
def patients():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Patient ORDER BY PatientID")
    patients = cursor.fetchall()
    conn.close()
    return render_template('patients.html', patients=patients)

@app.route('/patients/add', methods=['GET','POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']; age = request.form['age']
        gender = request.form['gender']; contact = request.form['contact']
        conn = get_connection(); cursor = conn.cursor()
        cursor.execute("INSERT INTO Patient (Name, Age, Gender, ContactNo) VALUES (%s,%s,%s,%s)",
                       (name, age, gender, contact))
        conn.commit(); conn.close()
        return redirect(url_for('patients'))
    return render_template('add_patient.html')

@app.route('/patients/edit/<int:id>', methods=['GET','POST'])
def edit_patient(id):
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        cursor.execute("UPDATE Patient SET Name=%s, Age=%s, Gender=%s, ContactNo=%s WHERE PatientID=%s",
                       (request.form['name'], request.form['age'], request.form['gender'], request.form['contact'], id))
        conn.commit(); conn.close()
        return redirect(url_for('patients'))
    cursor.execute("SELECT * FROM Patient WHERE PatientID=%s", (id,))
    patient = cursor.fetchone(); conn.close()
    return render_template('edit_patient.html', patient=patient)

@app.route('/patients/delete/<int:id>')
def delete_patient(id):
    try:
        conn = get_connection(); cursor = conn.cursor()
        cursor.execute("DELETE FROM Patient WHERE PatientID=%s", (id,))
        conn.commit(); conn.close()
        return redirect(url_for('patients'))
    except mysql.connector.IntegrityError as e:
        return f"Cannot delete patient {id} — referenced by other records. Error: {e}"

# ---------------- LENS CRUD ----------------
@app.route('/lenses')
def lenses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM lens")
    lenses = cursor.fetchall()
    print("DEBUG LENSES:", lenses)
    conn.close()
    return render_template('lenses.html', lenses=lenses)

@app.route('/lenses/add', methods=['GET', 'POST'])
def add_lens():
    if request.method == 'POST':
        lenstype = request.form['lenstype']
        material = request.form['material']
        colour = request.form['colour']
        coating = request.form['coating']
        otherspec = request.form['otherspec']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO lens (lenstype, material, colour, coating, otherspec)
            VALUES (%s, %s, %s, %s, %s)
        """, (lenstype, material, colour, coating, otherspec))
        conn.commit()
        conn.close()
        return redirect('/lenses')
    return render_template('add_lens.html')

@app.route('/lenses/edit/<int:id>', methods=['GET', 'POST'])
def edit_lens(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        LensType = request.form['LensType']
        Material = request.form['Material']
        Colour = request.form['Colour']
        Coating = request.form['Coating']
        OtherSpec = request.form['OtherSpec']

        cursor.execute("""
            UPDATE lens
            SET LensType=%s, Material=%s, Colour=%s, Coating=%s, OtherSpec=%s
            WHERE LensID=%s
        """, (LensType, Material, Colour, Coating, OtherSpec, id))
        conn.commit()
        conn.close()
        return redirect('/lenses')

    cursor.execute("SELECT * FROM lens WHERE LensID=%s", (id,))
    lens = cursor.fetchone()
    conn.close()
    return render_template('edit_lens.html', lens=lens)



@app.route('/lenses/delete/<int:id>')
def delete_lens(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM lens WHERE lensID=%s", (id,))
    conn.commit()
    conn.close()
    return redirect('/lenses')



# ---------------- PRESCRIPTIONS (CRUD: view / add / edit / delete) ----------------
@app.route('/prescriptions')
def prescriptions():
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT pr.PrescriptionID, p.PatientID, p.Name AS PatientName,
               pr.Spherical_Left, pr.Spherical_Right, pr.Cylindrical_Left, pr.Cylindrical_Right,
               pr.Addition, pr.PrescriptionDate, pr.AxisLeft, pr.AxisRight, pr.OtherNotes
        FROM Prescription pr
        JOIN Patient p ON pr.PatientID = p.PatientID
        ORDER BY pr.PrescriptionID
    """)
    pres = cursor.fetchall(); conn.close()
    return render_template('prescriptions.html', prescriptions=pres)

@app.route('/prescriptions/add', methods=['GET','POST'])
def add_prescription():
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        cursor.execute("""
            INSERT INTO Prescription (PatientID, Spherical_Left, Spherical_Right, Cylindrical_Left, Cylindrical_Right,
                                      Addition, PrescriptionDate, AxisLeft, AxisRight, OtherNotes)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            request.form['patient'], request.form['sph_l'], request.form['sph_r'],
            request.form['cyl_l'], request.form['cyl_r'], request.form['addition'],
            request.form['pdate'], request.form['axis_l'], request.form['axis_r'], request.form['notes']
        ))
        conn.commit(); conn.close()
        return redirect(url_for('prescriptions'))
    cursor.execute("SELECT PatientID, Name FROM Patient")
    patients = cursor.fetchall()
    conn.close()
    return render_template('add_prescription.html', patients=patients)

@app.route('/prescriptions/edit/<int:id>', methods=['GET','POST'])
def edit_prescription(id):
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        cursor.execute("""
            UPDATE Prescription SET PatientID=%s, Spherical_Left=%s, Spherical_Right=%s,
                Cylindrical_Left=%s, Cylindrical_Right=%s, Addition=%s, PrescriptionDate=%s,
                AxisLeft=%s, AxisRight=%s, OtherNotes=%s
            WHERE PrescriptionID=%s
        """, (
            request.form['patient'], request.form['sph_l'], request.form['sph_r'],
            request.form['cyl_l'], request.form['cyl_r'], request.form['addition'],
            request.form['pdate'], request.form['axis_l'], request.form['axis_r'], request.form['notes'], id
        ))
        conn.commit(); conn.close()
        return redirect(url_for('prescriptions'))
    cursor.execute("SELECT PatientID, Name FROM Patient")
    patients = cursor.fetchall()
    cursor.execute("SELECT * FROM Prescription WHERE PrescriptionID=%s", (id,))
    prescription = cursor.fetchone()
    conn.close()
    return render_template('edit_prescription.html', prescription=prescription, patients=patients)

@app.route('/prescriptions/delete/<int:id>')
def delete_prescription(id):
    try:
        conn = get_connection(); cursor = conn.cursor()
        cursor.execute("DELETE FROM Prescription WHERE PrescriptionID=%s", (id,))
        conn.commit(); conn.close()
        return redirect(url_for('prescriptions'))
    except mysql.connector.IntegrityError as e:
        return f"Cannot delete prescription {id} — referenced by other records. Error: {e}"

# ---------------- ORDERS (CRUD) ----------------
@app.route('/orders')
def orders():
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT o.OrderID, pr.PrescriptionID, p.Name AS PatientName, s.ShopName, l.LensType,
               o.Status, o.OrderDate, o.DeliveryDate
        FROM Orders o
        JOIN Prescription pr ON o.PrescriptionID = pr.PrescriptionID
        JOIN Patient p ON pr.PatientID = p.PatientID
        JOIN OpticalShop s ON o.ShopID = s.ShopID
        JOIN Lens l ON o.LensID = l.LensID
        ORDER BY o.OrderID;
    """)
    orders = cursor.fetchall(); conn.close()
    return render_template('orders.html', orders=orders)

# ---------------- ADD ORDER ----------------
@app.route('/orders/add', methods=['GET', 'POST'])
def add_order():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        PrescriptionID = request.form['prescription']
        ShopID = request.form['shop']
        LensID = request.form['lens']
        OrderDate = request.form['order_date']
        DeliveryDate = request.form['delivery_date']
        Status = request.form['status']

        try:
            cursor.execute("""
                INSERT INTO Orders (PrescriptionID, ShopID, LensID, OrderDate, DeliveryDate, Status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (PrescriptionID, ShopID, LensID, OrderDate, DeliveryDate, Status))
            conn.commit()
            print("✅ Order added successfully")
        except Exception as e:
            print("❌ Failed to add order:", e)

        conn.close()
        return redirect('/orders')

    # Populate dropdowns for GET request
    cursor.execute("SELECT PrescriptionID, PatientID FROM Prescription")
    prescriptions = cursor.fetchall()

    cursor.execute("SELECT ShopID, ShopName FROM OpticalShop")
    shops = cursor.fetchall()

    cursor.execute("SELECT LensID, LensType FROM Lens")
    lenses = cursor.fetchall()

    conn.close()
    return render_template('add_order.html', prescriptions=prescriptions, shops=shops, lenses=lenses)


# ---------------- EDIT ORDER ----------------
# ---------------- EDIT ORDER ----------------
@app.route('/orders/edit/<int:id>', methods=['GET', 'POST'])
def edit_order(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        PrescriptionID = request.form['prescription']
        ShopID = request.form['shop']
        LensID = request.form['lens']
        OrderDate = request.form['order_date']
        DeliveryDate = request.form['delivery_date']
        Status = request.form['status']

        # ✅ Step 1: Get the old status before updating
        cursor.execute("SELECT Status FROM Orders WHERE OrderID = %s", (id,))
        old_status = cursor.fetchone()['Status']

        # ✅ Step 2: Update the Orders table
        cursor.execute("""
            UPDATE Orders
            SET PrescriptionID=%s, ShopID=%s, LensID=%s,
                OrderDate=%s, DeliveryDate=%s, Status=%s
            WHERE OrderID=%s
        """, (PrescriptionID, ShopID, LensID, OrderDate, DeliveryDate, Status, id))
        conn.commit()

        # ✅ Step 3: If the status changed, log it in OrderTracking manually
        if Status != old_status:
            cursor.execute("""
                INSERT INTO OrderTracking (OrderID, UpdatedDate, Status, UpdatedBy)
                VALUES (%s, NOW(), %s, %s)
            """, (id, Status, 'System Auto'))
            conn.commit()

        conn.close()
        return redirect('/orders')

    # ✅ GET Request: Preload data for form
    cursor.execute("SELECT * FROM Orders WHERE OrderID=%s", (id,))
    order = cursor.fetchone()

    cursor.execute("SELECT PrescriptionID FROM Prescription")
    prescriptions = cursor.fetchall()

    cursor.execute("SELECT ShopID, ShopName FROM OpticalShop")
    shops = cursor.fetchall()

    cursor.execute("SELECT LensID, LensType FROM Lens")
    lenses = cursor.fetchall()

    conn.close()
    return render_template('edit_order.html', order=order,
                           prescriptions=prescriptions, shops=shops, lenses=lenses)



@app.route('/orders/delete/<int:id>')
def delete_order(id):
    try:
        conn = get_connection(); cursor = conn.cursor()
        cursor.execute("DELETE FROM Orders WHERE OrderID=%s", (id,))
        conn.commit(); conn.close()
        return redirect(url_for('orders'))
    except mysql.connector.IntegrityError as e:
        return f"Cannot delete order {id} — referenced by other records. Error: {e}"

# ---------------- ORDER TRACKING (CRUD) ----------------
# ---------------- ORDER TRACKING ----------------
@app.route('/ordertracking')
def ordertracking():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT t.TrackingID, o.OrderID, o.Status AS CurrentStatus,
               t.UpdatedDate, t.Status AS TrackingStatus, t.UpdatedBy
        FROM OrderTracking t
        JOIN Orders o ON t.OrderID = o.OrderID
        ORDER BY t.UpdatedDate DESC;
    """)
    trackings = cursor.fetchall()
    conn.close()
    return render_template('ordertracking.html', trackings=trackings)


# ---------------- ADD TRACKING ENTRY ----------------
@app.route('/ordertracking/add', methods=['GET', 'POST'])
def add_tracking():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        OrderID = request.form['orderid']
        UpdatedDate = request.form['updateddate']
        Status = request.form['status']
        UpdatedBy = request.form['updatedby']

        cursor.execute("""
            INSERT INTO OrderTracking (OrderID, UpdatedDate, Status, UpdatedBy)
            VALUES (%s, %s, %s, %s)
        """, (OrderID, UpdatedDate, Status, UpdatedBy))
        conn.commit()
        conn.close()
        return redirect('/ordertracking')

    # If it's a GET request, show the add form
    cursor.execute("SELECT OrderID FROM Orders")
    orders = cursor.fetchall()
    conn.close()
    return render_template('add_tracking.html', orders=orders)


@app.route('/tracking/edit/<int:id>', methods=['GET','POST'])
def edit_tracking(id):
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        cursor.execute("""
            UPDATE OrderTracking SET OrderID=%s, UpdatedDate=%s, Status=%s, UpdatedBy=%s WHERE TrackingID=%s
        """, (request.form['orderid'], request.form['updateddate'], request.form['status'], request.form['updatedby'], id))
        conn.commit(); conn.close()
        return redirect(url_for('tracking'))
    cursor.execute("SELECT OrderID FROM Orders")
    orders = cursor.fetchall()
    cursor.execute("SELECT * FROM OrderTracking WHERE TrackingID=%s", (id,))
    tr = cursor.fetchone()
    conn.close()
    return render_template('edit_tracking.html', tracking=tr, orders=orders)

@app.route('/tracking/delete/<int:id>')
def delete_tracking(id):
    conn = get_connection(); cursor = conn.cursor()
    cursor.execute("DELETE FROM OrderTracking WHERE TrackingID=%s", (id,))
    conn.commit(); conn.close()
    return redirect(url_for('tracking'))

# ---------------- REPORTS ----------------
@app.route('/reports')
def reports():
    conn = get_connection(); cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT s.ShopName,
               COUNT(o.OrderID) AS TotalOrders,
               AVG(DATEDIFF(o.DeliveryDate, o.OrderDate)) AS AvgDeliveryDays
        FROM OpticalShop s
        LEFT JOIN Orders o ON s.ShopID = o.ShopID
        GROUP BY s.ShopName
        ORDER BY TotalOrders DESC;
    """)
    report_data = cursor.fetchall(); conn.close()
    return render_template('reports.html', reports=report_data)

# ---------------- NESTED QUERY: Top 3 Most Active Shops ----------------
@app.route('/topshops')
def topshops():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Nested Query: selects top 3 shops by comparing each shop’s order count
    cursor.execute("""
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
    """)
    top_shops = cursor.fetchall()
    conn.close()
    return render_template('topshops.html', topshops=top_shops)


if __name__ == '__main__':
    app.run(debug=True)
