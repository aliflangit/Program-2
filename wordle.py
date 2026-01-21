import random

# List kata 5 huruf dalam bahasa Indonesia (50 kata)
kata_list = ["rumah", "besar", "kecil", "putih", "hitam", 
             "hijau", "merah", "tanah", "hujan", "angin", 
             "panas", "sejuk", "tajam", "bulat", "datar", 
             "lurus", "cepat", "ribut", "sedih", "marah", 
             "takut", "yakin", "benar", "salah", "indah", 
             "jelek", "mahal", "murah", "keras", "basah", 
             "manis", "pahit", "segar", "pinta", "tulis", 
             "suara", "irama", "senda", "kisah", "tokoh", 
             "layar", "fokus", "pikir", "ingat", "paham", 
             "ajari", "usaha", "modal", "hasil", "biaya"
             ]

def wordle_game():
    kata_rahasia = random.choice(kata_list).upper()
    print("🎉 Selamat datang di Game Wordle! 🎉")
    print("Tebak kata 5 huruf. Anda punya 5 kesempatan.")
    print("🟢 = benar posisi, 🟡 = ada tapi posisi salah, ⚫ = tidak ada")

    attempt = 1
    while attempt <= 5:
        while True:
            tebakan = input(f"Tebakan {attempt}/5: ").strip().upper()
            if len(tebakan) != 5 or not tebakan.isalpha():
                print("❌ Tebakan harus 5 huruf alfabet!")
                continue
            break

        if tebakan == kata_rahasia:
            print("🎉 Selamat! Anda menebak benar! 🎉")
            return

        feedback = []
        for i in range(5):
            if tebakan[i] == kata_rahasia[i]:
                feedback.append("🟢")
            elif tebakan[i] in kata_rahasia:
                feedback.append("🟡")
            else:
                feedback.append("⚫")

        print("".join(feedback))
        attempt += 1

    print(f"😢 Maaf, kesempatan habis. Kata yang benar adalah: {kata_rahasia}")

if __name__ == "__main__":
    wordle_game()