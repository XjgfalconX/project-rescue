import sqlite3

playerTable = input("Which table do you wish to edit?\n1. Customer\n2. Dev\n3. Game\n4. Order\n")

conn = sqlite3.connect('identifier.sqlite')
cursor = conn.cursor()

def editCustomer():
    """Edits customer table"""
    customerId = input("Enter the Customer ID to update: ").strip()
    column = input("Which field do you want to edit? (first_name, last_name, contact): ").strip()
    newValue = input(f"Enter the new value for {column}: ").strip()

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
def editDev():
    """Edits dev table"""
    devId = input("Enter the Dev ID to update: ").strip()
    column = input("Which field do you want to edit? (first_name, last_name, contact): ").strip()
    newValue = input(f"Enter the new value for {column}: ").strip()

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
def editGame():
    """Edits game table"""
    gameId = input("Enter the Game ID to update: ").strip()
    column = input("Which field do you want to edit? (dev_id, name, price): ").strip()
    newValue = input(f"Enter the new value for {column}: ").strip()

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
def editOrder():
    """Edits order table"""
    orderId = input("Enter the Order ID to update: ").strip()
    column = input("Which field do you want to edit? (customer_id, order_date, amount): ").strip()
    newValue = input(f"Enter the new value for {column}: ").strip()

    allowedColumns = {"customer_id", "order_date", "amount"}

    if column in allowedColumns:
        query = f"UPDATE Order SET {column} = ? WHERE order_id = ?"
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
def addCustomer():
    """Adds to customer table"""
    try:
        customerId = int(input("Enter new Customer ID: ").strip())
        firstName = input("Enter first name: ").strip()
        lastName = input("Enter last name: ").strip()
        contact = input("Enter contact info: ").strip()

        if not firstName or not lastName or not contact:
            print("All fields are required.")



#Delete

