from operasi import tambah, kurang, perkalian

a = float(input("pertama masukan angka yang ingin dihitung: "))
b = float(input("kedua masukan angka yang ingin dihitung: "))
pilihan= input("Pilih Operasi (tambah/kurang/perkalian): ")

if pilihan == "tambah":
    print(tambah(a, b))

elif pilihan == "kurang":
    print(kurang(a, b))

elif pilihan == "perkalian":
    print(perkalian(a, b))