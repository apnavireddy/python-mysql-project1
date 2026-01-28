import mysql.connector
from datetime import date

# database connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Apnavi@2003",
    database="appu"
)

cursor = con.cursor()

cart = []
customer_phone = ""

# main menu
def MainMenu():
    while True:
        print("\n===== FRUIT SHOP =====")
        print("1.Owner")
        print("2.Customer")
        print("3.Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            OwnerLogin()
        elif ch == 2:
            CustomerMenu()
        else:
            break

# owner login
def OwnerLogin():
    username = input("Username: ")
    password = input("Password: ")

    cursor.execute("SELECT * FROM owner WHERE username=%s AND password=%s",(username, password))

    if cursor.fetchone():
        print("Login Successful")
        OwnerMenu()
    else:
        print("Invalid login")

# owner menu
def OwnerMenu():
    while True:
        print("""
----- OWNER MENU -----
1.Add Fruit
2.Update Fruit
3.View Fruits
4.Delete Fruit
5.Daily Profit
6.Item-wise Profit
7.Back
""")

        ch = int(input("Choice: "))

        if ch == 1:
            AddFruit()
        elif ch == 2:
            UpdateFruit()
        elif ch == 3:
            ViewFruits()
        elif ch == 4:
            DeleteFruit()
        elif ch == 5:
            DailyProfit()
        elif ch == 6:
            ItemProfit()
        elif ch==7:
            break
        else:
            print("invalid choice")


# CUSTOMER MENU 
def CustomerMenu():
    global cart, customer_phone
    cart = []

    # Validate phone number (without strip)
    while True:
        customer_phone = input("Enter phone number (10 digits): ")
        if customer_phone.isdigit() and len(customer_phone) == 10:
            break
        else:
            print("Invalid phone number! Please enter a 10-digit number.")

    while True:
        print("""------------- CUSTOMER MENU ----------------
             1. View Fruits
             2. Add to Cart
             3. View Cart
             4. Generate Bill
             5. Back """)
        choice = input("Choice: ")
        if choice.isdigit():
            ch = int(choice)
        else:
            print("Invalid input! Enter a number.")
            continue

        if ch == 1:
            ViewFruits()
        elif ch == 2:
            AddToCart()
        elif ch == 3:
            ViewCart()
        elif ch == 4:
            Bill()
            break
        elif ch == 5:
            break
        else:
            print("Invalid choice!")

#  CART 
def AddToCart():
    fid = int(input("Fruit ID: "))
    qty = int(input("Quantity: "))

    cursor.execute("SELECT quantity FROM fruits WHERE id=%s",(fid,))

    row = cursor.fetchone()

    if row and row[0] >= qty:
        cart.append((fid, qty))
        print("Added to cart")
    else:
        print("Insufficient stock")

def ViewCart():
    total = 0
    print("\n--- CART ---")

    for fid, qty in cart:
        cursor.execute("SELECT name, sellprice FROM fruits WHERE id=%s",(fid,))
        name, price = cursor.fetchone()
        amt = price * qty
        total += amt
        print(name, "x", qty, "=", amt)

    print("Total =", total)

#BILL
def Bill():
    global customer_phone
    total = 0

    print("\n=========== BILL ===========")
    print("Date :", date.today())
    print("Phone:", customer_phone)
    print("----------------------------")

    for fid, qty in cart:
        cursor.execute("SELECT name, sellprice, costprice FROM fruits WHERE id=%s",(fid,))
        name, sp, cp = cursor.fetchone()

        cursor.execute("UPDATE fruits SET quantity = quantity - %s WHERE id=%s",(qty, fid))

        cursor.execute("""INSERT INTO sales(fruit_id, qty, sellprice, costprice, saledate, phone)VALUES (%s,%s,%s,%s,%s,%s)""",(fid, qty, sp, cp, date.today(), customer_phone))

        amount = sp * qty
        total += amount
        print(name, "x", qty, "=", amount)

    con.commit()
    cart.clear()

    print("----------------------------")
    print("TOTAL =", total)
    print("============================")

# add fruits
def AddFruit():
    name = input("Fruit Name: ").strip()
    cost_price = float(input("Cost Price: "))
    selling_price = float(input("Selling Price: "))
    quantity = int(input("Quantity: "))

    # Check if fruit already exists
    cursor.execute("SELECT * FROM fruits WHERE name=%s", (name,))
    if cursor.fetchone():
        print(f"'{name}' is already present in the inventory!")
        return

    # Insert new fruit
    cursor.execute(
        "INSERT INTO fruits (name, cost_price, selling_price, quantity) VALUES (%s, %s, %s, %s)",
        (name, cost_price, selling_price, quantity)
    )
    con.commit()
    print(f"'{name}' added successfully!")

#view fruits

def ViewFruits():
    cursor.execute("SELECT * FROM fruits")
    print("\nID  Name  Sell  Cost  Qty")

    for f in cursor.fetchall():
        print(f)

#update fruits
def UpdateFruit():
    id = int(input("Fruit ID: "))
    sp = float(input("New selling price: "))
    qty = int(input("New quantity: "))

    cursor.execute("UPDATE fruits SET sellprice=%s, quantity=%s WHERE id=%s",(sp, qty, id))
    con.commit()
    print("Updated successfully")

#delete fruit
def DeleteFruit():
    id = int(input("Fruit ID: "))
    cursor.execute("DELETE FROM fruits WHERE id=%s", (id,))
    con.commit()
    print("Deleted successfully")

#daily profit
def DailyProfit():
    cursor.execute(""" SELECT SUM((sellprice - costprice) * qty) FROM sales WHERE saledate = %s""",(date.today(),))

    p = cursor.fetchone()[0]
    print("Today's Profit:", p if p else 0)
#item profit

def ItemProfit():
    cursor.execute("""SELECT fruits.name, SUM((sales.sellprice - sales.costprice) * qty) FROM sales JOIN fruits ON sales.fruit_id = fruits.id GROUP BY fruits.name""" )

    print("\nItem-wise Profit")
    for row in cursor.fetchall():
        print(row)


MainMenu()
#database connection close
cursor.close()
con.close()
print("Database connection closed")
