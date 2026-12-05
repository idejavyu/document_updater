import pathlib
import sqlite3

def get_connection() -> sqlite3.Connection:
    DB_PATH = pathlib.Path("../data/database.db")
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection

def init_db() -> None:
    connection = get_connection()
    try:
        with connection:
            connection.execute("PRAGMA foreign_keys = ON;")

            connection.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    position TEXT NOT NULL,
                    phone_number TEXT,
                    is_responsible INTEGER NOT NULL DEFAULT 0 CHECK (is_responsible IN (0, 1))
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    number INTEGER NOT NULL UNIQUE,
                    employee_id INTEGER NOT NULL,
                    building TEXT NOT NULL,
                    room TEXT NOT NULL,
                    description TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'in_progress', 'done')),
                    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
                    repair_ticket_number INTEGER,
                    seal_act_number INTEGER,
                    FOREIGN KEY (employee_id) REFERENCES employees (id) ON DELETE RESTRICT
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS materials (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    quantity REAL NOT NULL DEFAULT 0.0 CHECK (quantity >= 0),
                    price REAL NOT NULL DEFAULT 0.0 CHECK (price >= 0),
                    type TEXT NOT NULL,
                    responsible_id INTEGER NOT NULL,
                    FOREIGN KEY (responsible_id) REFERENCES employees (id) ON DELETE RESTRICT
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS writeOffAct (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    number TEXT NOT NULL UNIQUE,
                    date_created TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
                    employee_id INTEGER NOT NULL,
                    position_snapshot TEXT,
                    date_from TEXT NOT NULL,
                    date_to TEXT NOT NULL,
                    FOREIGN KEY (employee_id) REFERENCES employees (id) ON DELETE RESTRICT
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS write_off_act_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    act_id INTEGER NOT NULL,
                    material_id INTEGER NOT NULL,
                    quantity REAL NOT NULL CHECK (quantity > 0),
                    price REAL NOT NULL DEFAULT 0.0 CHECK (price >= 0),
                    FOREIGN KEY (act_id) REFERENCES writeOffAct (id) ON DELETE CASCADE,
                    FOREIGN KEY (material_id) REFERENCES materials (id) ON DELETE RESTRICT
                )
            """)
    finally:
        connection.close()

if __name__ == "__main__":
    print("db.py")
    init_db()