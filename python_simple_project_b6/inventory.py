import sqlite3

# Connect to database
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER,
    price REAL,
    category TEXT
)
""")
conn.commit()


# ---------------- CRUD OPERATIONS ---------------- #

def add_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    category = input("Enter category: ")

    cursor.execute(
        "INSERT INTO products (name, quantity, price, category) VALUES (?, ?, ?, ?)",
        (name, quantity, price, category)
    )
    conn.commit()
    print("✅ Product added successfully!")


def view_products():
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    if not rows:
        print("⚠️ No products found.")
        return

    print("\nID | Name | Quantity | Price | Category")
    print("-" * 50)
    for row in rows:
        print(row)


def update_product():
    id = int(input("Enter product ID to update: "))
    quantity = int(input("Enter new quantity: "))

    cursor.execute(
        "UPDATE products SET quantity = ? WHERE id = ?",
        (quantity, id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        print("❌ Product not found!")
    else:
        print("✅ Product updated successfully!")


def delete_product():
    id = int(input("Enter product ID to delete: "))

    cursor.execute("DELETE FROM products WHERE id = ?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        print("❌ Product not found!")
    else:
        print("✅ Product deleted successfully!")


# ---------------- EXTRA FEATURES ---------------- #

def search_product():
    name = input("Enter product name to search: ")

    cursor.execute("SELECT * FROM products WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("⚠️ No matching product found.")


def low_stock():
    cursor.execute("SELECT * FROM products WHERE quantity < 5")
    rows = cursor.fetchall()

    if rows:
        print("⚠️ Low Stock Products:")
        for row in rows:
            print(row)
    else:
        print("✅ No low stock items.")


# ---------------- MENU ---------------- #

def menu():
    while True:
        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Search Product")
        print("6. Low Stock Check")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_product()
        elif choice == '2':
            view_products()
        elif choice == '3':
            update_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            search_product()
        elif choice == '6':
            low_stock()
        elif choice == '7':
            print("Exiting program...")
            break
        else:
            print("❌ Invalid choice! Try again.")


# Run program
menu()

# Close connection
conn.close()