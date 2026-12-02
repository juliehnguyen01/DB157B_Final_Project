
import psycopg2


def connect_database():
    connection = psycopg2.connect(
        database="ecommerce_db"
    )

    return connection


if __name__ == "__main__":
    connection = connect_database()

    print("Successfully connected to the database!")

    connection.close()
