import unittest

# Fungsi untuk simulasi koneksi dan pemutusan koneksi ke DB
def koneksi_ke_db():
    print("[terhubung ke db]")
    # Mengembalikan nilai simulasi koneksi (misalnya string)
    return "koneksi_db_simulasi"

def putus_koneksi_db(db):
    print("[tidak terhubung ke db {}]".format(db))

# Kelas yang akan diuji
class User:
    username = ""
    aktif = False

    def __init__(self, db, username):
        self.username = username

    def set_aktif(self):
        self.aktif = True

# Kelas Unit Test yang menggunakan setUp dan tearDown
class TestUser(unittest.TestCase):
    
    # Metode yang dijalankan SEBELUM setiap test case
    def setUp(self):
        # Setup (Persiapan): Koneksi DB dilakukan di sini
        self.db = koneksi_ke_db()
        self.dicoding = User(self.db, "dicoding")
        print("Setup: Objek User dibuat")
        
    # Metode yang dijalankan SETELAH setiap test case
    def tearDown(self):
        # Teardown (Pembersihan): Koneksi DB diputus di sini
        putus_koneksi_db(self.db)
        print("Teardown: Objek User dihapus")

    ## --- Test Cases --- ##
    
    # Test Case 1
    def test_user_default_not_active(self):
        # Cukup gunakan objek 'self.dicoding' yang sudah disiapkan di setUp()
        self.assertFalse(self.dicoding.aktif)  # tidak aktif secara default
        print("Test 1 Selesai")

    # Test Case 2
    def test_user_is_active(self):
        # Cukup gunakan objek 'self.dicoding' yang sudah disiapkan di setUp()
        self.dicoding.set_aktif()  # aktifkan user baru
        self.assertTrue(self.dicoding.aktif)
        print("Test 2 Selesai")

if __name__ == "__main__":
    # Test Runner
    unittest.main()