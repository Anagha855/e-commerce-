import csv
import os
import sqlite3
from contextlib import closing
from typing import Iterable, Tuple


DATA_DIR = "data"
DB_PATH = "ecom.db"


TABLE_DEFINITIONS = {
    "users": """
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            email TEXT UNIQUE,
            city TEXT
        )
    """,
    "products": """
        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL
        )
    """,
    "orders": """
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
    "order_items": """
        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """,
    "payments": """
        CREATE TABLE payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            amount REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """,
}


CSV_CONFIG = {
    "users": (
        "users.csv",
        ("user_id", "name", "age", "gender", "email", "city"),
        (int, str, int, str, str, str),
    ),
    "products": (
        "products.csv",
        ("product_id", "product_name", "category", "price"),
        (int, str, str, float),
    ),
    "orders": (
        "orders.csv",
        ("order_id", "user_id", "order_date", "total_amount"),
        (int, int, str, float),
    ),
    "order_items": (
        "order_items.csv",
        ("order_item_id", "order_id", "product_id", "quantity"),
        (int, int, int, int),
    ),
    "payments": (
        "payments.csv",
        ("payment_id", "order_id", "payment_method", "payment_status", "amount"),
        (int, int, str, str, float),
    ),
}


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def drop_tables(conn: sqlite3.Connection) -> None:
    with conn:
        for table in CSV_CONFIG.keys():
            conn.execute(f"DROP TABLE IF EXISTS {table};")


def create_tables(conn: sqlite3.Connection) -> None:
    with conn:
        for ddl in TABLE_DEFINITIONS.values():
            conn.execute(ddl)


def read_csv(filename: str, columns: Tuple[str, ...], converters: Tuple) -> Iterable[Tuple]:
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            converted = []
            for col, converter in zip(columns, converters):
                value = row[col]
                converted.append(converter(value) if converter else value)
            yield tuple(converted)


def load_table(conn: sqlite3.Connection, table: str, data: Iterable[Tuple], columns: Tuple[str, ...]) -> None:
    placeholders = ", ".join(["?"] * len(columns))
    column_list = ", ".join(columns)
    query = f"INSERT INTO {table} ({column_list}) VALUES ({placeholders});"
    with conn:
        conn.executemany(query, data)


def populate_database(conn: sqlite3.Connection) -> None:
    load_sequence = ["users", "products", "orders", "order_items", "payments"]
    for table in load_sequence:
        filename, columns, converters = CSV_CONFIG[table]
        data = list(read_csv(filename, columns, converters))
        load_table(conn, table, data, columns)


def main() -> None:
    if not os.path.isdir(DATA_DIR):
        raise FileNotFoundError(
            f"Data directory '{DATA_DIR}' not found. Run the generator first."
        )

    with closing(get_connection()) as conn:
        drop_tables(conn)
        create_tables(conn)
        populate_database(conn)


if __name__ == "__main__":
    main()

