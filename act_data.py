import pathlib
import sqlite3
from num2words import num2words

def get_connection() -> sqlite3.Connection:
    db_path = pathlib.Path("data/database.db")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection

def format_count_with_words(count: int) -> str:
    words = num2words(count, lang="uk").strip()
    return f"{count} ({words})"

def format_sum_in_words(amount: float) -> str:
    whole = int(round(amount))
    words = num2words(whole, lang="uk").strip()
    return words[:1].upper() + words[1:] if words else ""

def format_employee_name(full_name: str) -> str:
    parts = full_name.strip().split()
    if len(parts) >= 2:
        surname, first_name = parts[0], parts[1]
        return f"{first_name} {surname.upper()}"
    return full_name.strip()

def get_act_context(act_number: str) -> dict:
    connection = get_connection()
    try:
        act_row = connection.execute(
            """
            SELECT
                w.id,
                w.number,
                w.date_created AS date,
                w.date_from,
                w.date_to,
                COALESCE(w.position_snapshot, e.position) AS position,
                e.full_name AS employee
            FROM writeOffAct w
            JOIN employees e ON e.id = w.employee_id
            WHERE w.number = ?;
            """,
            (act_number,),
        ).fetchone()

        if act_row is None:
            raise ValueError(f"Act number {act_number} not found")

        item_rows = connection.execute(
            """
            SELECT
                w.id,
                m.name,
                m.type,
                w.quantity,
                w.price,
                ROUND(w.quantity * w.price, 2) AS total
            FROM write_off_act_items w
            JOIN materials m ON m.id = w.material_id
            WHERE w.act_id = ?
            ORDER BY w.id;
            """,
            (act_row["id"],),
        ).fetchall()

        items = [dict(row) for row in item_rows]
        total_sum = round(sum(item["total"] for item in items), 2)

        return {
            "number": act_row["number"],
            "date": act_row["date"],
            "date_from": act_row["date_from"],
            "date_to": act_row["date_to"],
            "employee": format_employee_name(act_row["employee"]),
            "position": act_row["position"],
            "items": items,
            "items_count_text": format_count_with_words(len(items)),
            "total_sum": total_sum,
            "total_sum_words": format_sum_in_words(total_sum),
        }
    finally:
        connection.close()

if __name__ == "__main__":
    print(get_act_context(1))