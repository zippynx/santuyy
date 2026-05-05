def tampilkan(data):
    print("\n--- DAFTAR TUGAS ---")
    if not data:
        print("Belum ada tugas.")
        return

    for i, tugas in enumerate(data, 1):
        status = "✅" if tugas["done"] else "❌"
        print(f"{i}. {tugas['task']} [{status}]")


def tambah(data):
    teks = input("Masukkan tugas baru: ").strip()
    if not teks:
        print("❌ Tidak boleh kosong!")
        return
    data.append({"task": teks, "done": False})
    print("✅ Tugas ditambahkan!")


def toggle_selesai(data):
    if not data:
        print("Tidak ada tugas.")
        return

    tampilkan(data)
    try:
        nomor = int(input("Pilih nomor tugas: "))
        if 1 <= nomor <= len(data):
            idx = nomor - 1
            data[idx]["done"] = not data[idx]["done"]
            status = "selesai" if data[idx]["done"] else "belum selesai"
            print(f"✔️ Status diubah jadi: {status}")
        else:
            print("❌ Nomor tidak valid!")
    except ValueError:
        print("❌ Harus angka!")


def hapus(data):
    if not data:
        print("Tidak ada tugas.")
        return

    tampilkan(data)
    try:
        nomor = int(input("Nomor tugas yang ingin dihapus: "))
        if 1 <= nomor <= len(data):
            tugas = data.pop(nomor - 1)
            print(f"🗑️ '{tugas['task']}' dihapus.")
        else:
            print("❌ Nomor tidak valid!")
    except ValueError:
        print("❌ Harus angka!")


def bersihkan_selesai(data):
    sebelum = len(data)
    data[:] = [t for t in data if not t["done"]]
    terhapus = sebelum - len(data)
    print(f"🧹 Menghapus {terhapus} tugas yang sudah selesai.")


def jalankan_todo():
    daftar_tugas = []

    while True:
        print("\n" + "="*35)
        print("        APLIKASI TO-DO LIST")
        print("="*35)
        print("1. Lihat Daftar Tugas")
        print("2. Tambah Tugas")
        print("3. Tandai Selesai / Batal")
        print("4. Hapus Tugas")
        print("5. Bersihkan yang Selesai")
        print("0. Keluar")
        print("="*35)

        pilihan = input("Pilih menu (0-5): ")

        if pilihan == '0':
            print("👋 Program dimatikan.")
            break
        elif pilihan == '1':
            tampilkan(daftar_tugas)
        elif pilihan == '2':
            tambah(daftar_tugas)
        elif pilihan == '3':
            toggle_selesai(daftar_tugas)
        elif pilihan == '4':
            hapus(daftar_tugas)
        elif pilihan == '5':
            bersihkan_selesai(daftar_tugas)
        else:
            print("⚠️ Pilihan tidak valid!")


if __name__ == "__main__":
    jalankan_todo()