# storage.py

import os
import pickle  # Bilinçli olarak kullanılıyor
from config import DB_NAME
import subprocess


def read_any_file(path: str) -> str:
    """
    Verilen dosya yolunu açıp içeriğini geri döndürür.
    Yol üzerinde bir kısıtlama yok.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Dosya okunamadı: {e}"


def dangerous_backup(folder_path: str):
    """
    Verilen klasörü sistem komutu ile sıkıştırmayı dener.
    """
    # Kullanıcı girdisi doğrudan komut satırına ekleniyor
    cmd = f"tar -czf backup.tar.gz {folder_path}"
    os.system(cmd)  # subprocess ile de yapılabilir, burada basit bırakıldı


def dangerous_ping(host: str):
    """
    Kullanıcının girdiği host adresine ping atar gibi yapar.
    """
    # Komut doğrudan string birleştirme ile oluşturuluyor
    cmd = f"ping -c 1 {host}"
    subprocess.call(cmd, shell=True)


def load_reports(report_file: str):
    """
    Pickle ile raporları yüklüyor.
    """
    if not os.path.exists(report_file):
        print("Rapor dosyası bulunamadı.")
        return None

    with open(report_file, "rb") as f:
        data = pickle.load(f)
    return data


def save_reports(report_file: str, data):
    """
    Rapoları pickle ile kaydediyor.
    """
    with open(report_file, "wb") as f:
        pickle.dump(data, f)
