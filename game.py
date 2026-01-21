# Game Tebak Angka
# Angka rahasia: 999

def game_tebak_angka():
    print("Selamat datang di Game Tebak Angka!")
    angka_rahasia = 999
    while True:
        try:
            tebakan = int(input("Tebak angka: "))
            if tebakan == angka_rahasia:
                print("Ck, kali ini kamu benar")
                break
            else:
                print("Wlee, anda stuck di loop saya")
                if tebakan < angka_rahasia:
                    print("Angka rahasia lebih besar dari tebakan Anda.")
                else:
                    print("Angka rahasia lebih kecil dari tebakan Anda.")
                print("")
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat.")

if __name__ == "__main__":
    game_tebak_angka()
