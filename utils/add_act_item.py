import pathlib
import sqlite3

ACT_ID = 1
MATERIAL_ID = 4
QUANTITY = 1.0
PRICE = None


def get_connection() -> sqlite3.Connection:
    db_path = pathlib.Path("../data/database.db")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection


def main() -> None:
    connection = get_connection()
    try:
        with connection:
            act_row = connection.execute(
                "SELECT id, number FROM writeOffAct WHERE id = ?;",
                (ACT_ID,),
            ).fetchone()
            if act_row is None:
                raise ValueError(f"Акт з ID={ACT_ID} не знайдено.")

            mat_row = connection.execute(
                "SELECT id, name, price FROM materials WHERE id = ?;",
                (MATERIAL_ID,),
            ).fetchone()
            if mat_row is None:
                raise ValueError(f"Матеріал з ID={MATERIAL_ID} не знайдено.")

            item_price = float(mat_row["price"]) if PRICE is None else float(PRICE)

            cursor = connection.execute(
                """
                INSERT INTO write_off_act_items (act_id, material_id, quantity, price)
                VALUES (?, ?, ?, ?);
                """,
                (ACT_ID, MATERIAL_ID, float(QUANTITY), item_price),
            )
        print(
            f"Додано позицію (ID={cursor.lastrowid}) до акта №{act_row['number']}: "
            f"{mat_row['name']} | к-сть={QUANTITY} | ціна={item_price}"
        )
    finally:
        connection.close()


if __name__ == "__main__":
    main()