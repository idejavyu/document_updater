from db import get_connection, init_db

NUMBER = 1
EMPLOYEE_ID = 1
POSITION_SNAPSHOT = None 
DATE_FROM = "2026-11-01"
DATE_TO = "2026-11-30"


def main() -> None:
    init_db()
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO writeOffAct (number, employee_id, position_snapshot, date_from, date_to)
                VALUES (?, ?, ?, ?, ?);
                """,
                (NUMBER, EMPLOYEE_ID, POSITION_SNAPSHOT, DATE_FROM, DATE_TO),
            )
        print(f"Added write off act '{NUMBER}', ID={cursor.lastrowid}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()