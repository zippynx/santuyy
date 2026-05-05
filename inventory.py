import json
import os

INVENTORY_FILE = "data_inventory.json"

def load_inventory():
    if os.path.exists(INVENTORY_FILE):
        with open(INVENTORY_FILE, 'r') as file:
            return json.load(file)
    return []

def save_inventory(data):
    with open(INVENTORY_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def show_inventory(data):
    if not data:
        print("📭 Inventory masih kosong.")
        return

    print("\n📋 Daftar Inventory:")
    for idx, item in enumerate(data, 1):
        print(f"{idx}. {item['nama']} - {item['jumlah']} unit")

def tambah_barang(data):
    try:
        nama = input("Nama barang: ")
        jumlah = int(input("Jumlah: "))
        data.append({'nama': nama, 'jumlah': jumlah})
        print("✅ Barang ditambahkan!")
    except ValueError:
        print("❌ Jumlah harus berupa angka!")

def hapus_barang(data):
    show_inventory(data)
    try:
        idx = int(input("Nomor barang yang ingin dihapus: ")) - 1
        if 0 <= idx < len(data):
            barang = data.pop(idx)
            print(f"🗑️ Barang '{barang['nama']}' dihapus.")
        else:
            print("❌ Nomor tidak valid.")
    except ValueError:
        print("❌ Input harus angka!")

def main():
    inventory = load_inventory()

    while True:
        print("\n=== INVENTORY BARANG ===")
        print("1. Tampilkan semua barang")
        print("2. Tambah barang")
        print("3. Hapus barang")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == '1':
            show_inventory(inventory)

        elif pilihan == '2':
            tambah_barang(inventory)
            save_inventory(inventory)

        elif pilihan == '3':
            hapus_barang(inventory)
            save_inventory(inventory)

        elif pilihan == '4':
            print("👋 Terima kasih!")
            break

        else:
            print("⚠️ Pilihan tidak valid!")

if __name__ == "__main__":
    main()