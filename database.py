import sqlite3

def create_customer_table():

    connect = sqlite3.connect("car_service.db")

    cursor = connect.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS Customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL)""")

    connect.commit()

    connect.close()

def save_customer(name, phone):

    connect = sqlite3.connect("car_service.db")

    cursor = connect.cursor()

    cursor.execute("INSERT INTO Customers (name, phone) VALUES (?, ?)", (name, phone))

    connect.commit()

    connect.close()

def get_all_customers():

    connect = sqlite3.connect("car_service.db")

    cursor = connect.cursor()
    
    cursor.execute("SELECT * FROM Customers")

    records = cursor.fetchall()

    connect.close()

    return records

def update_customer(customer_id, name, phone):

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()

    cursor.execute("""UPDATE Customers 
        SET name = ?, phone = ? 
        WHERE customer_id = ?""", (name, phone, customer_id))

    connect.commit()
    
    connect.close()

def delete_customer(customer_id):
    
    connect = sqlite3.connect("car_service.db")
        
    cursor = connect.cursor()

    cursor.execute("""DELETE FROM Customers
        WHERE customer_id = ?""", (customer_id,))

    connect.commit()
        
    connect.close()


def create_serviceTable():
    connect = sqlite3.connect("car_service.db")
                              
    cursor = connect.cursor()
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS Services 
        (service_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        service_name TEXT NOT NULL,
        price REAL NOT NULL)""")
        
    connect.commit()
    
    connect.close()

def save_service(service_name, price):

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    cursor.execute("INSERT INTO Services (service_name, price) VALUES (?,?)" (price, service_name))

    connect.commit()
    
    connect.close()

def get_Services():

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    cursor.execute("SELECT * FROM Services")
    
    records = cursor.fetchall()
    
    connect.close()
    
    return records 

def update_service(service_id, service_name, price):
    connect = sqlite3.connect("car_service.db")
    cursor = connect.cursor()

    cursor.execute("""UPDATE Services
        SET service_name = ?, price = ?
        WHERE service_id = ?""", (service_name, price, service_id))
    connect.commit()
    connect.close()

def delete_service():
    connect = sqlite3.connect("car_service.db")
    cursor = connect.cursor()

    cursor.execute("""DELETE FROM Services
        WHERE service_id = ?""", (service_id, ))
    connect.commit()
    connect.close()

def create_appointment_table():
    connect = sqlite3.connect("car_service.db")
    cursor = connect.cursor()
    #linking id's to customer
    cursor.execute("""CREATE TABLE IF NOT EXISTS Appointments ( 
            appointment_id INTEGER PRIMARY KEY 
        AUTOINCREMENT, 
            customer_id, INTEGER NOT NULL, 
            service_id, INTEGER NOT NULL,
            appointment_date, TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES Customers (customer_id), 
            FOREIGN KEY (service_id) REFERENCES Services (service_id))""")
    connect.commit()
    connect.close()

def save_appointemnt(customer_id, service_id, appointment_date):
    connect = sqlite3.connect("car_service.db")
    cursor = connect.cursor()
    #creating appointments using ID's 
    cursor.execute("""INSERT INTO Appointments(
        customer_id, service_id, appointment_date) VALUES (?,?,?)""", 
        (customer_id, service_id, appointment_date))
    
    connect.commit()
    connect.close()


def get_appointments():
    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    #displaying names as opposed to the ID's 
    cursor.execute("""SELECT 
    Appointments.appointment_id, Customers.name, Services.service_name,
    Appointments.appointment_date
    FROM Appointments
    JOIN Customers ON Appointments.customer_id = Customers.customer_id
    JOIN Services ON Appointments.service_id = Services.service_id""")
    
    records = cursor.fetchall() 
    connect.close()
    return records

def update_appointment(appointment_id, customer_id, service_id, appointment date):
    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    cursor.execute("""UPDATE Appointments 
    SET customer_id = ?, service_id = ?, appointment_date = ?
    WHERE appointment_id = ?""", (customer_id, service_id, appointment_date, appointment_id))

    connect.commit()
    connect.close()

def delete_appointment(appointment_id):
    
    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    #removing selected appointment
    cursor.execute("""DELETE FROM Appointments
        WHERE appointment_id = ?""", (appointment_id,)))
    
    connect.commit()
    
    connect.close()
                    
create_customer_table()
create_service_table()
create_appointment_table()
