
import hashlib
from db import get_conn

def hash_pass(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    conn = get_conn()
    c = conn.cursor()

    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                  (username, hash_pass(password)))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def login(username, password):
    conn = get_conn()
    c = conn.cursor()

    c.execute("SELECT password FROM users WHERE username=?", (username,))
    row = c.fetchone()
    conn.close()

    if row and row[0] == hash_pass(password):
        return True
    return False
