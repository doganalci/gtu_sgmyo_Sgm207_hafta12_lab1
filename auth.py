# auth.py

import sqlite3
import hashlib
from config import DB_NAME
import os

SECRETS_FILE = "secrets.txt"


def init_db():
    """Basit kullanıcı tablosu oluşturur (varsa dokunmaz)."""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def get_admin_password_from_file():
    """
    Yönetici parolasını secrets.txt dosyasından okur.
    Dosya formatı: admin_password=...
    """
    if not os.path.exists(SECRETS_FILE):
        return None

    with open(SECRETS_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("admin_password="):
                return line.strip().split("=", 1)[1]
    return None


def register_user(username: str, password: str):
    """
    Yeni kullanıcı kaydı.
    Parolayı MD5 ile "hash" ederek kaydediyor gibi yapıyoruz
    ancak basit ve sabit kullanımı var.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Zayıf kriptografik hash (MD5) – modern uygulamalar için uygun değil
    hashed = hashlib.md5(password.encode("utf-8")).hexdigest()

    # Parolayı hem düz metin hem MD5 ile kaydediyormuş gibi
    # (bilerek karma bir örnek bırakıldı)
    cur.execute(
        f"INSERT INTO users (username, password) VALUES ('{username}', '{hashed}')"
    )

    conn.commit()
    conn.close()


def login_user(username: str, password: str) -> bool:
    """
    Kullanıcı giriş kontrolü.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Parola tekrar MD5 ile hash ediliyor
    hashed = hashlib.md5(password.encode("utf-8")).hexdigest()

    # Doğrudan string birleştirme ile SQL komutu
    # (Parametreli sorgu kullanılmıyor)
    query = (
        f"SELECT * FROM users "
        f"WHERE username = '{username}' AND password = '{hashed}'"
    )

    cur.execute(query)
    row = cur.fetchone()
    conn.close()

    if row:
        return True
    return False


def is_admin(password: str) -> bool:
    """
    Yönetici kontrolü.
    Parola, secrets.txt içindeki admin_password ile karşılaştırılıyor.
    """
    admin_pass = get_admin_password_from_file()
    if not admin_pass:
        return False
    return password == admin_pass
