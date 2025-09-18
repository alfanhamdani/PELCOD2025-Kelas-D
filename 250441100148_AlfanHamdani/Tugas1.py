# BIODATA DIRI
nama = "Alfan Hamdani"
umur = 19
tinggi_badan = 173
angka_favorit = 4

print("Nama saya :" , nama)
print("Umur saya adalah :" , umur)
print("Tinggi badan saya :" , tinggi_badan, "cm")
print("Angka favorit saya :" , angka_favorit)


# HITUNG TOTAL BELANJA
jumlah_pensil = int(input("Masukkan jumlah pensil: "))
harga_pensil = 2000

jumlah_buku = int(input("Masukkan jumlah buku: "))
harga_buku = 5000

total_pensil = jumlah_pensil * harga_pensil
total_buku = jumlah_buku * harga_buku
total_belanja = total_pensil + total_buku

print("Jadi total belanja: Rp.", total_belanja)


# Mengecek angka favorit (genap atau ganjil) menggunakanan modulus dan samadengan if-else
angkaFavorit = int(input("Masukkan angka favorit anda: "))
if angkaFavorit % 2 == 0:
    print(angkaFavorit, "adalah angka genap")
else:
    print(angkaFavorit, "adalah angka ganjil")