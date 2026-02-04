import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "productos.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL CHECK(precio >= 0),
        stock INTEGER NOT NULL CHECK(stock >= 0),
        activo BOOLEAN NOT NULL DEFAULT 1
    );
    """)
    conn.commit()
    conn.close()

    #agregar un nuevo campo 'categoria' a la tabla productos 
    conn = get_db()
    conn.execute("""
        ALTER TABLE productos ADD COLUMN categoria TEXT DEFAULT 'General';
    """)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Base de datos Productos Creada con exito:", DB_PATH)

