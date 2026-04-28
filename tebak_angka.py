import random

def mulai_game():
    angka_rahasia = random.randint(1, 10)
    percobaan = 0
    print("🎮 Selamat datang di Game Tebak Angka!")
    print("Saya sudah memilih angka dari 1 sampai 10. Tebak ya!")

    while True:
        try:
            tebakan = int(input("Masukkan tebakanmu: "))
            percobaan += 1

            if tebakan < angka_rahasia:
                print("Terlalu kecil! 🔽")
            elif tebakan > angka_rahasia:
                print("Terlalu besar! 🔼")
            else:
                print(f"🎉 Benar! Angkanya adalah {angka_rahasia}. Kamu menebak dalam {percobaan} kali.")
                break
        except ValueError:
            print("❗ Masukkan angka yang valid!")

while True:
    mulai_game()
    main_lagi = input("Mau main lagi? (y/n): ").lower()
    if main_lagi != 'y':
        print("👋 Terima kasih sudah bermain!")
        break
