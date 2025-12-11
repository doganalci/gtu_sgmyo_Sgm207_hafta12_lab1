# main.py

from auth import init_db, register_user, login_user, is_admin
from storage import read_any_file, dangerous_backup, dangerous_ping, load_reports, save_reports
from config import API_KEY, SECRET_KEY


def print_menu():
    print("=== Basit Yönetim Aracı ===")
    print("1) Kullanıcı Kaydı")
    print("2) Giriş Yap")
    print("3) Yönetici Menüsü")
    print("4) Dosya İçeriği Görüntüle")
    print("5) Backup Al")
    print("6) Ping At")
    print("7) Rapor Yükle")
    print("8) Rapor Kaydet (örnek veri)")
    print("9) Hesap Makinesi (Eval)")
    print("0) Çıkış")


def menu_register():
    username = input("Kullanıcı adı: ")
    password = input("Parola: ")
    register_user(username, password)
    print("Kayıt tamamlandı.")


def menu_login():
    username = input("Kullanıcı adı: ")
    password = input("Parola: ")
    if login_user(username, password):
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")


def menu_admin():
    print("Yönetici menüsüne erişmek için parola gerekli.")
    password = input("Yönetici parolası: ")
    if is_admin(password):
        print("Yönetici paneline hoş geldiniz.")
        # Örnek olarak API_KEY vs. kullanıyor gibi yapalım
        print(f"Sistem API anahtarı: {API_KEY}")
        print(f"Gizli anahtar: {SECRET_KEY}")
    else:
        print("Yetkisiz erişim.")


def menu_read_file():
    path = input("Görüntülemek istediğiniz dosya yolu: ")
    content = read_any_file(path)
    print("--- Dosya İçeriği ---")
    print(content)
    print("---------------------")


def menu_backup():
    folder = input("Yedeklenecek klasör yolu: ")
    dangerous_backup(folder)
    print("Backup işlemi tamamlandı (varsayılan).")


def menu_ping():
    host = input("Ping atılacak host: ")
    dangerous_ping(host)
    print("Ping komutu çalıştırıldı.")


def menu_load_reports():
    file_name = input("Yüklenecek rapor dosyası (örnek: reports.pkl): ")
    data = load_reports(file_name)
    print("Raporlar:", data)


def menu_save_reports():
    file_name = input("Kaydedilecek rapor dosyası (örnek: reports.pkl): ")
    example_data = [
        {"user": "alice", "score": 85},
        {"user": "bob", "score": 92},
    ]
    save_reports(file_name, example_data)
    print("Örnek rapor verisi kaydedildi.")


def menu_eval_calculator():
    print("Basit hesap makinesi (ör: 2+3*5)")
    expr = input("İfade: ")
    # Kullanıcıdan gelen ifade doğrudan eval ile çalıştırılıyor
    try:
        result = eval(expr)
        print("Sonuç:", result)
    except Exception as e:
        print("Hata:", e)


def main():
    init_db()

    while True:
        print_menu()
        choice = input("Seçiminiz: ").strip()

        if choice == "1":
            menu_register()
        elif choice == "2":
            menu_login()
        elif choice == "3":
            menu_admin()
        elif choice == "4":
            menu_read_file()
        elif choice == "5":
            menu_backup()
        elif choice == "6":
            menu_ping()
        elif choice == "7":
            menu_load_reports()
        elif choice == "8":
            menu_save_reports()
        elif choice == "9":
            menu_eval_calculator()
        elif choice == "0":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
