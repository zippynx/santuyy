import math

def jalankan_kalkulator():
    print("="*30)
    print("   KALKULATOR PYTHON SEDERHANA")
    print("="*30)
    print("Operasi yang tersedia:")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("5. Modulo / Sisa Bagi (%)")
    print("6. Faktorial (!)")
    print("0. Keluar")
    print("="*30)

    while True:
        pilihan = input("\nMasukkan nomor operasi (0-6): ")

        if pilihan == '0':
            print("Kalkulator dimatikan. Terima kasih, Faruq!")
            break

        if pilihan in ['1', '2', '3', '4', '5']:
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))

                if pilihan == '1':
                    print(f"Hasil: {angka1} + {angka2} = {angka1 + angka2}")
                elif pilihan == '2':
                    print(f"Hasil: {angka1} - {angka2} = {angka1 - angka2}")
                elif pilihan == '3':
                    print(f"Hasil: {angka1} * {angka2} = {angka1 * angka2}")
                elif pilihan == '4':
                    if angka2 == 0:
                        print("Error: Tidak bisa membagi dengan angka nol (0)!")
                    else:
                        print(f"Hasil: {angka1} / {angka2} = {angka1 / angka2}")
                elif pilihan == '5':
                    print(f"Hasil: {angka1} % {angka2} = {angka1 % angka2}")
                    
            except ValueError:
                print("Error: Input tidak valid! Harap masukkan angka.")

        elif pilihan == '6':
            try:
                # Faktorial butuh bilangan bulat (integer)
                angka = int(input("Masukkan bilangan bulat (positif): "))
                if angka < 0:
                    print("Error: Faktorial tidak terdefinisi untuk angka negatif!")
                else:
                    hasil = math.factorial(angka)
                    print(f"Hasil: {angka}! = {hasil}")
            except ValueError:
                print("Error: Harap masukkan bilangan bulat (bukan desimal atau huruf)!")
                
        else:
            print("Pilihan tidak valid! Silakan masukkan nomor 0 sampai 6.")

if __name__ == "__main__":
    jalankan_kalkulator()