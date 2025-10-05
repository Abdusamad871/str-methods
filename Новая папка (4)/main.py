# 1-masala
ism = input("Ismingizni kiriting: ")
familiya = input("Familiyangizni kiriting: ")
natija = (ism + " " + familiya).upper()
print("Natija:", natija)


# 2-masala
gap = input("Biror gap kiriting: ")
harflar_soni = len(gap.replace(" ", ""))  # bo'shliqlarni olib tashlab sanaydi
print("Gapdagi harflar soni:", harflar_soni)


# 3-masala
matn = input("Matn kiriting: ")
soz = input("Qaysi so‘zni qidiramiz? ")
indeks = matn.find(soz)
if indeks != -1:
    print(f"'{soz}' so‘zi {indeks}-indeksda joylashgan.")
else:
    print(f"'{soz}' so‘zi topilmadi.")


# 4-masala
matn = input("Matn kiriting: ")
tozalangan = matn.replace(" ", "")
print("Bo‘sh joylarsiz matn:", tozalangan)


# 5-masala
matn = input("Matn kiriting: ")
sozlar = matn.split()        # so‘zlarga ajratadi
teskari = " ".join(sozlar[::-1])  # so‘zlarni teskari tartibda birlashtiradi
print("Teskari tartibda:", teskari)
