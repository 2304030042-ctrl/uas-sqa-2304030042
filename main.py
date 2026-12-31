from operasi import tambah, kurang, perkalian, bagi

a = float(input("pertama masukan angka yang ingin dihitung: "))
b = float(input("kedua masukan angka yang ingin dihitung: "))
pilihan= input("Pilih Operasi (tambah/kurang/perkalian/bagi): ")

if pilihan == "tambah":
    print(tambah(a, b))

elif pilihan == "kurang":
    print(kurang(a, b))

elif pilihan == "perkalian":
    print(perkalian(a, b))

elif pilihan == "bagi":
    if b == 0:
        print("angka 0 gabisa dibagi")
    else:
        print(bagi(a, b))
    
