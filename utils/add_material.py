from db import get_connection, init_db

NAME = "Картридж для принтера"
QUANTITY = 3.0
PRICE = 150.0
TYPE = "запчастина"  # запчастина чи витратний матеріал
RESPONSIBLE_ID = 1


def main() -> None:
    init_db()
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO materials (name, quantity, price, type, responsible_id)
                VALUES (?, ?, ?, ?, ?);
                """,
                (NAME, QUANTITY, PRICE, TYPE, RESPONSIBLE_ID),
            )
        print(f"Added material '{NAME}', ID={cursor.lastrowid}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()