
from database import connect_database


def run_query(query, values=None):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(query, values)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results


def view_customers():
    customers = run_query(
        "SELECT * FROM customers ORDER BY customer_id LIMIT 10;"
    )

    print("\nCUSTOMERS")

    for customer in customers:
        print(f"ID: {customer[0]} | Name: {customer[1]} | Email: {customer[2]} | Region: {customer[3]}")


def view_products():
    products = run_query(
        "SELECT * FROM products ORDER BY product_id LIMIT 10;"
    )

    print("\nPRODUCTS")

    for product in products:
        print(f"ID: {product[0]} | Name: {product[1]} | Category: {product[2]} | Price: ${product[3]:.2f}")


def search_products():
    print("\nCategories: Books, Clothes, Electronics, Food, Toys")

    category = input("Enter a category: ")

    products = run_query(
        "SELECT * FROM products WHERE LOWER(category) = LOWER(%s) ORDER BY product_id LIMIT 10;",
        (category,)
    )

    if not products:
        print("No products found.")

    for product in products:
        print(f"ID: {product[0]} | Name: {product[1]} | Price: ${product[3]:.2f}")


def view_customer_orders():
    customer_id = input("Enter customer ID: ")

    if not customer_id.isdigit():
        print("Please enter a valid customer ID.")
        return

    orders = run_query(
        "SELECT * FROM orders WHERE customer_id = %s ORDER BY order_id LIMIT 10;",
        (customer_id,)
    )

    if not orders:
        print("No orders found.")

    for order in orders:
        print(f"Order ID: {order[0]} | Date: {order[2]} | Status: {order[3]}")


def calculate_order_total():
    order_id = input("Enter order ID: ")

    if not order_id.isdigit():
        print("Please enter a valid order ID.")
        return

    result = run_query(
        "SELECT get_order_total(%s) FROM orders WHERE order_id = %s;",
        (order_id, order_id)
    )

    if result and result[0][0] is not None:
        print(f"Order Total: ${result[0][0]:.2f}")
    else:
        print("Order not found or has no items.")


def view_category_sales():
    sales = run_query(
        "SELECT * FROM category_sales ORDER BY category;"
    )

    print("\nSALES BY CATEGORY")

    for category in sales:
        print(f"{category[0]} | Quantity: {category[1]} | Sales: ${category[2]:,.2f}")


def main():
    while True:
        print("\n====================================")
        print("     E-COMMERCE DATABASE SYSTEM")
        print("====================================")
        print("1. View Customers")
        print("2. View Products")
        print("3. Search Products by Category")
        print("4. View Customer Orders")
        print("5. Calculate Order Total")
        print("6. View Sales by Category")
        print("7. Exit")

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
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
