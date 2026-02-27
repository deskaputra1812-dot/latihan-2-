angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

if angka1 > angka2 :
    terbesar = angka1
elif angka2 > angka1 :
    terbesar = angka2
else :
    terbesar = angka1
    print("Kedua angka sama")

print("Angka Terbesar: ", terbesar) 