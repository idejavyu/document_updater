from db import get_connection, init_db

NUMBER = 101
EMPLOYEE_ID = 1
BUILDING = "Відділ ІОТ"
ROOM = "204"
DESCRIPTION = "Опис"
STATUS = "new"  # 'new', 'in_progress', 'done'
REPAIR_TICKET_NUMBER = None
SEAL_ACT_NUMBER = None


def main() -> None:
    init_db()
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO requests (
                    number, employee_id, building, room, description,
                    status, repair_ticket_number, seal_act_number
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    NUMBER,
                    EMPLOYEE_ID,
                    BUILDING,
                    ROOM,
                    DESCRIPTION,
                    STATUS,
                    REPAIR_TICKET_NUMBER,
                    SEAL_ACT_NUMBER,
                ),
            )
        print(f"Added request №{NUMBER}, ID={cursor.lastrowid}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()