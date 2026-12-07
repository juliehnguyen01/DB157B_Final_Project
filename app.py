from database import connect_database


def view_customers():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers LIMIT 10")
    customers = cursor.fetchall()

    print("\nCUSTOMER LIST")
    print("-" * 80)
    print(f"{'ID':<6}{'Name':<20}{'Email':<35}{'Region':<10}")
    print("-" * 80)

    for customer in customers:
        print(f"{customer[0]:<6}{customer[1]:<20}{customer[2]:<35}{customer[3]:<10}")

    print("-" * 80)

    cursor.close()
    connection.close()


def view_products():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM products LIMIT 10")
    products = cursor.fetchall()

    print("\nPRODUCT LIST")
    print("-" * 65)
    print(f"{'ID':<6}{'Product Name':<20}{'Category':<20}{'Price':>12}")
    print("-" * 65)

    for product in products:
        price = f"${product[3]:,.2f}"
        print(f"{product[0]:<6}{product[1]:<20}{product[2]:<20}{price:>12}")

    print("-" * 65)

    cursor.close()
    connection.close()


def search_products():
    category = input("Enter product category: ")

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM products
        WHERE LOWER(category) = LOWER(%s)
        LIMIT 10
        """,
        (category,)
    )

    products = cursor.fetchall()

    if not products:
        print("No products found.")
    else:
        print(f"\nPRODUCTS IN CATEGORY: {category.upper()}")
        print("-" * 65)
        print(f"{'ID':<6}{'Product Name':<20}{'Category':<20}{'Price':>12}")
        print("-" * 65)

        for product in products:
            price = f"${product[3]:,.2f}"
            print(f"{product[0]:<6}{product[1]:<20}{product[2]:<20}{price:>12}")

        print("-" * 65)

    cursor.close()
    connection.close()


def view_customer_orders():
    customer_id = input("Enter customer ID: ")

    if not customer_id.isdigit():
        print("Invalid customer ID.")
        return

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM orders
        WHERE customer_id = %s
        LIMIT 10
        """,
        (customer_id,)
    )

    orders = cursor.fetchall()

    if not orders:
        print("No orders found.")
    else:
        print(f"\nORDERS FOR CUSTOMER {customer_id}")
        print("-" * 65)
        print(f"{'Order ID':<15}{'Customer ID':<15}{'Order Date':<15}{'Status':<15}")
        print("-" * 65)

        for order in orders:
            order_date = str(order[2])
            print(f"{order[0]:<15}{order[1]:<15}{order_date:<15}{order[3]:<15}")

        print("-" * 65)

    cursor.close()
    connection.close()


def calculate_order_total():
    order_id = input("Enter order ID: ")

    if not order_id.isdigit():
        print("Invalid order ID.")
        return

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT order_id FROM orders WHERE order_id = %s",
        (order_id,)
    )

    if cursor.fetchone() is None:
        print("Order not found.")
    else:
        cursor.execute(
            "SELECT get_order_total(%s)",
            (order_id,)
        )

        total = cursor.fetchone()[0]

        if total is None:
            total = 0

        print("\nORDER SUMMARY")
        print("-" * 35)
        print("Order ID:", order_id)
        print(f"Order Total: ${total:,.2f}")
        print("-" * 35)

    cursor.close()
    connection.close()


def view_category_sales():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM category_sales")
    sales = cursor.fetchall()

    print("\nSALES BY CATEGORY")
    print("-" * 65)
    print(f"{'Category':<20}{'Total Quantity':>18}{'Total Sales':>22}")
    print("-" * 65)

    for sale in sales:
        quantity = f"{sale[1]:,}"
        total = f"${sale[2]:,.2f}"

        print(f"{sale[0]:<20}{quantity:>18}{total:>22}")

    print("-" * 65)

    cursor.close()
    connection.close()


def create_order():
    try:
        customer_id = int(input("Enter customer ID: "))
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    connection = connect_database()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT customer_id FROM customers WHERE customer_id = %s",
            (customer_id,)
        )

        if cursor.fetchone() is None:
            print("Customer not found.")
            return

        cursor.execute(
            "SELECT price FROM products WHERE product_id = %s",
            (product_id,)
        )

        product = cursor.fetchone()

        if product is None:
            print("Product not found.")
            return

        price = product[0]

        cursor.execute(
            """
            INSERT INTO orders (customer_id, order_date, status)
            VALUES (%s, CURRENT_DATE, 'Pending')
            RETURNING order_id
            """,
            (customer_id,)
        )

        order_id = cursor.fetchone()[0]

        cursor.execute(
            """
            INSERT INTO order_items
            (order_id, product_id, quantity, unit_price)
            VALUES (%s, %s, %s, %s)
            """,
            (order_id, product_id, quantity, price)
        )

        connection.commit()

        print("\nORDER CREATED SUCCESSFULLY!")
        print("-" * 40)
        print("Order ID:", order_id)
        print("Customer ID:", customer_id)
        print("Product ID:", product_id)
        print("Quantity:", quantity)
        print(f"Unit Price: ${price:,.2f}")
        print(f"Order Total: ${price * quantity:,.2f}")
        print("Status: Pending")
        print("-" * 40)

    except Exception as error:
        connection.rollback()
        print("Unable to create order:", error)

    finally:
        cursor.close()
        connection.close()


def main():
    while True:
        print()
        print("============================================")
        print("         E-COMMERCE DATABASE SYSTEM")
        print("============================================")
        print("1. View Customers")
        print("2. View Products")
        print("3. Search Products by Category")
        print("4. View Customer Orders")
        print("5. Calculate Order Total")
        print("6. View Sales by Category")
        print("7. Create New Order")
        print("8. Exit")
        print("============================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_customers()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_products()

        elif choice == "4":
            view_customer_orders()

        elif choice == "5":
            calculate_order_total()

        elif choice == "6":
            view_category_sales()

        elif choice == "7":
            create_order()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()