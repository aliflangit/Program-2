# Program untuk mengecek apakah suatu angka ganjil atau genap

def cek_ganjil_genap():
    try:
        angka = int(input("Masukkan angka: "))
        if angka % 2 == 0:
            print(f"Angka {angka} termasuk angka genap.")
        else:
            print(f"Angka {angka} termasuk angka ganjil.")
    except ValueError:
        print("Input tidak valid. Masukkan angka bulat.")

if __name__ == "__main__":
    cek_ganjil_genap()

print("Program selesai.")