import sqlite3
conn = sqlite3.connect('identifier.sqlite')
cursor = conn.cursor()

def editCustomer(customerId, column, newValue):
    """Edits customer table"""
    allowedColumns = {"first_name", "last_name", "contact"}

    if column in allowedColumns:
        query = f"UPDATE Customer SET {column} = ? WHERE customer_id = ?"
        cursor.execute(query, (newValue, customerId))
        conn.commit()

        if cursor.rowcount > 0:
            print("Customer record updated")
        else:
            print(f"No customer found with ID '{customerId}'")
    else:
        print("Invalid column name. Choose first_name, last_name, or contact")

    return
def editDev(devId, column, newValue):
    """Edits dev table"""
    allowedColumns = {"first_name", "last_name", "contact"}

    if column in allowedColumns:
        query = f"UPDATE Dev SET {column} = ? WHERE dev_id = ?"
        cursor.execute(query, (newValue, devId))
        conn.commit()

        if cursor.rowcount > 0:
            print("Dev record updated")
        else:
            print(f"No Dev found with ID '{devId}'")
    else:
        print("Invalid column name. Choose first_name, last_name, or contact")

    return
def editGame(gameId, column, newValue):
    """Edits game table"""


    allowedColumns = {"dev_id", "name", "price"}

    if column in allowedColumns:
        query = f"UPDATE Game SET {column} = ? WHERE game_id = ?"
        cursor.execute(query, (newValue, gameId))
        conn.commit()

        if cursor.rowcount > 0:
            print("Game record updated")
        else:
            print(f"No Game found with ID '{gameId}'")
    else:
        print("Invalid column name. Choose dev_id, name, or price")
    return
def editOrder(orderId, column, newValue):
    """Edits order table"""


    allowedColumns = {"customer_id", "order_date", "amount"}

    if column in allowedColumns:
        query = f"UPDATE \"Order\" SET {column} = ? WHERE order_id = ?"
        cursor.execute(query, (newValue, orderId))
        conn.commit()

        if cursor.rowcount > 0:
            print("Order record updated")
        else:
            print(f"No Order found with ID '{orderId}'")
    else:
        print("Invalid column name. Choose customer_id, order_date, amount")
    return

#Report
def reportCustomers():
    """Gets the records from customer table"""
    cursor.execute("SELECT customer_id, first_name, last_name, contact FROM Customer")
    rows = cursor.fetchall()
    print("\n--- All Customers ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} {row[2]} | Contact: {row[3]}")


#Add
def addCustomer(customerId, firstName, lastName, contact ):
    """Adds to customer table"""
    try:
        if not firstName or not lastName or not contact:
            print("All fields are required.")
            return
        query = "INSERT INTO Customer (customer_id, first_name, last_name, contact) VALUES (?, ?, ?, ?)"
        cursor.execute(query, (customerId, firstName, lastName, contact))
        conn.commit()
        print("Customer record added")
    except ValueError:
        print("You put one of the values wrong")
    except sqlite3.IntegrityError:
        print(f"Error: A customer with ID '{customerId}' already exists.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

def addDev(devId, firstName, lastName, contact ):
    """Adds to customer table"""
    try:
        if not firstName or not lastName or not contact:
            print("All fields are required.")
            return
        query = "INSERT INTO Dev (dev_id, first_name, last_name, contact) VALUES (?, ?, ?, ?)"
        cursor.execute(query, (devId, firstName, lastName, contact))
        conn.commit()
        print("Dev record added")
    except ValueError:
        print("You put one of the values wrong")
    except sqlite3.IntegrityError:
        print(f"Error: A Dev with ID '{devId}' already exists.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

def addGame(gameId, devId, name, price):
    """Adds to game table"""
    try:
        if not devId or not name or not price:
            print("All fields are required.")
            return
        query = "INSERT INTO Game (game_id, dev_id, name, price) VALUES (?, ?, ?, ?)"
        cursor.execute(query, (gameId, devId, name, price))
        conn.commit()
        print("Game record added")
    except ValueError:
        print("You put one of the values wrong")
    except sqlite3.IntegrityError:
        print(f"Error: A game with ID '{gameId}' already exists")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

def addOrder(orderId, customerId, orderDate, amount):
    """Adds to order table"""
    try:
        if not customerId or not orderDate or not amount:
            print("All fields are required.")
            return
        query = "INSERT INTO \"order\" (order_id, customer_id, order_date, amount) VALUES (?, ?, ?, ?)"
        cursor.execute(query, (orderId, customerId, orderDate, amount))
        conn.commit()
        print("Customer record added")
    except ValueError:
        print("You put one of the values wrong")
    except sqlite3.IntegrityError:
        print(f"Error: A customer with ID '{orderId}' already exists.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")



#Delete

def deleteCustomer():
    """Deletes customer table"""
    try:
