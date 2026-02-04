import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import db

def checkConnect(
    conn=db.connect,
):
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1;")
            result = cursor.fetchone()
            return result is not None
    except Exception as e:
        print(f"Connection check failed: {e}")
        return False
