import sqlite3

playerTable = input("Which table do you wish to edit?\n1. Customer\n2. Dev\n3. Game\n4. Order\n")

conn = sqlite3.connect('identifier.sqlite')
cursor = conn.cursor()

def editCustomer():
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
    return
def editOrder():
    return

