#sistem manajemen perpustakaan
import datetime
import os
import string
import random
novel = {
    'Judul Buku':'Judul_novel',
    'Penulis':'Penulis_novel',
    'Tahun Terbit': 'tahun',
    'Tanggal Terakhir Pinjam': datetime.datetime(1111,1,30),
    'Status' : 'Status_sedia'
}

data_buku = {}
while True:
    os.system("cls")
    print(f"{'Selamat datang di Camedia':^20}")
    print("="*100)
    print(f"{'Silahkan lengkapi data berikut:':^20}\n")
    novel_camedia = dict.fromkeys(novel.keys())
    novel_camedia['Judul Buku'] = input("Judul Buku\t : ")
    novel_camedia['Penulis'] = input("Penulis\t: ")
    tahun_terbit = int(input("Tahun buku terbit\t: "))
    bulan_terbit = int(input("Bulan buku terbit\t: "))
    hari_terbit = int(input("Hari buku terbit\t: "))
    novel_camedia['Tahun Terbit'] = datetime.datetime(tahun_terbit,bulan_terbit,hari_terbit)
    tahun_pinjam = int(input("Tahun buku dipinjam\t: "))
    bulan_pinjam = int(input("Bulan buku dipinjam\t: "))
    hari_pinjam = int(input("Hari buku dipinjam\t: "))
    novel_camedia['Tahun Terakhir Pinjam'] = datetime.datetime(tahun_pinjam,bulan_pinjam,hari_pinjam)
    novel_camedia['Status']=input("Status Buku\t: ")

    Keys = ''.join((random.choice(string.ascii_uppercase)for i in range(6)))
    data_buku.update({Keys:novel_camedia})
    print(f"\n{'Keys':<8}{'Judul':<25}{'Penulis':<20}{'Tahun Terbit':<15}{'Terakhir Pinjam':<18}{'Status':<10}")
    print("="*100)
    for buku_novel in data_buku:
        keys = buku_novel
        Judul = data_buku[keys]['Judul Buku']
        Penulis = data_buku[keys]['Penulis']
        Tahun_terbit = data_buku[keys]['Tahun Terbit'].strftime("%x")
        Tahun_pinjam = data_buku[keys]['Tahun Terakhir Pinjam'].strftime("%x")
        Status = data_buku[keys]['Status']
        print(f"{keys:<8}{Judul:<25}{Penulis:<20}{Tahun_terbit:<15}{Tahun_pinjam:<18}{Status:<10}")
    print("\n")
    is_done = input("Ada tambahan buku?\t ")
    if is_done == "n":
        break
print("\nTerima kasih telah mengunjungi Camedia")