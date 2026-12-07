
import os
from pathlib import Path
from contextlib import contextmanager

# Windows DLL dependency
_dll_handle = None

pg_bin = r"C:\Program Files\PostgreSQL\19\bin"

if os.name == "nt" and os.path.isdir(pg_bin):
    _dll_handle = os.add_dll_directory(pg_bin)
import ladybug as lb

# Project root: Project/
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DB_PATH = PROJECT_ROOT / "knowledge_graph.lbdb"

# One shared, read-only database instance
db = lb.Database(str(DB_PATH), read_only=True)


@contextmanager
def get_connection():
    """Create and close a connection for each API operation."""
    conn = lb.Connection(db)
    try:
        yield conn
    finally:
        conn.close()
