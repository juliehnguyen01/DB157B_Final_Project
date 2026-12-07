from database import connect_database


def view_customers():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers LIMIT 10;")
    customers = cursor.fetchall()

    for customer in customers:
        print(customer)

    cursor.close()
    connection.close()


def view_products():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM products LIMIT 10;")
    products = cursor.fetchall()

    for product in products:
        print(product)

    cursor.close()
    connection.close()


def main():
    while True:
        print("\n====================================")
        print("     E-COMMERCE DATABASE SYSTEM")
        print("====================================")
        print("1. View Customers")
        print("2. View Products")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_customers()

        elif choice == "2":
            view_products()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
