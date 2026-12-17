import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "shopping.db"

SAMPLE_PRODUCTS = [
    ("P001", "AsterBook Pro 14", "Laptop", 58999, "Aster", "Intel Core i5, 16GB RAM, 512GB SSD, 14-inch display", 8,
     "A lightweight 14-inch laptop with Intel Core i5, 16GB RAM and 512GB SSD. Suitable for programming, college work and everyday multitasking."),
    ("P002", "NovaBook Air 15", "Laptop", 54999, "Nova", "AMD Ryzen 5, 16GB RAM, 512GB SSD, 15.6-inch display", 5,
     "A 15.6-inch laptop with AMD Ryzen 5, 16GB RAM and 512GB SSD. Suitable for programming and multitasking."),
    ("P003", "CodeMate 15", "Laptop", 62999, "CodeMate", "Intel Core i7, 16GB RAM, 1TB SSD, 15.6-inch display", 3,
     "A laptop with Intel Core i7, 16GB RAM and 1TB SSD. Offers more storage and processing headroom, but costs more than 60000 rupees."),
    ("P004", "StudyTab 11", "Tablet", 24999, "StudyTab", "8GB RAM, 256GB storage, 11-inch display", 12,
     "An 11-inch tablet with 8GB RAM and 256GB storage for reading, notes and media."),
    ("P005", "SoundBeat ANC", "Headphones", 4999, "SoundBeat", "Active noise cancellation, 30-hour battery", 0,
     "Wireless headphones with active noise cancellation and up to 30-hour battery life. Currently out of stock."),
    ("P006", "KeyPro Mechanical", "Accessory", 3499, "KeyPro", "Mechanical keyboard, USB-C, compact layout", 15,
     "A compact mechanical keyboard with USB-C connection for desk setups and programming.")
]

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price INTEGER NOT NULL,
                brand TEXT NOT NULL,
                specs TEXT NOT NULL,
                stock INTEGER NOT NULL,
                description TEXT NOT NULL
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count == 0:
            conn.executemany("""
                INSERT INTO products
                (id, name, category, price, brand, specs, stock, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, SAMPLE_PRODUCTS)

def rows_to_dicts(rows):
    return [dict(row) for row in rows]
