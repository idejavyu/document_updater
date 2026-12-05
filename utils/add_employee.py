from db import get_connection, init_db

FULL_NAME = "Бойченко Максим Андрійович"
DEPARTMENT = "Технічний відділ"
POSITION = "Спеціаліст"
PHONE_NUMBER = "+380971264392"
IS_RESPONSIBLE = 1


def main() -> None:
    init_db()
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO employees (full_name, department, position, phone_number, is_responsible)
                VALUES (?, ?, ?, ?, ?);
                """,
                (FULL_NAME, DEPARTMENT, POSITION, PHONE_NUMBER, IS_RESPONSIBLE),
            )
        print(f"Employee added, ID={cursor.lastrowid}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()