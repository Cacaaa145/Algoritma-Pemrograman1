print("LATIHAN\n")
print("Nomor 1")
peminjaman = [ 
{"nama": "Rina", "judul": "Algoritma Dasar", "hari_terlambat": 2},     
{"nama": "Bima", "judul": "Struktur Data", "hari_terlambat": 0},   
{"nama": "Rina", "judul": "Basis Data", "hari_terlambat": 4},  
{"nama": "Sari", "judul": "Jaringan Komputer", "hari_terlambat": 1},  
{"nama": "Bima", "judul": "Pemrograman Web", "hari_terlambat": 3}  
] 
def rekap_denda(data):
    hasil = {}
    tarif_denda = 2000

    for item in data:
        nama = item["nama"]
        denda = item ["hari_terlambat"]*tarif_denda
        if nama not in hasil:
            hasil [nama] = {"total_buku":0,"total_denda":0}
        hasil[nama]["total_buku"] += 1
        hasil[nama]["total_denda"] += denda
    return hasil

output = rekap_denda(peminjaman)
print("{")
for nama, info in output.items():
    print(f'"{nama}",{info},')
print("}\n")
print("Nomor 2")
absensi = [  
{"nama": "Dina", "jam_kerja": 9},  
{"nama": "Riko", "jam_kerja": 8},  
{"nama": "Dina", "jam_kerja": 10},  
{"nama": "Santi", "jam_kerja": 7},  
{"nama": "Riko", "jam_kerja": 11}  
] 
def rekap_lembur(data):
    hasil = {}
    jam_normal = 8
    upah_lembur = 25000

    for item in data:
        nama = item["nama"]
        jam_kerja = item["jam_kerja"]

        if jam_kerja > jam_normal:
            jam_lembur = jam_kerja - jam_normal
        else:
            jam_lembur = 0
        if nama not in hasil:
            hasil [nama] = {"total_jam_kerja":0,"total_upah_lembur":0}
        hasil [nama]["total_jam_kerja"] += jam_kerja
        hasil [nama]["total_upah_lembur"] += jam_lembur * upah_lembur
    return hasil
rekap = rekap_lembur(absensi)
for nama, info in rekap.items():
    print(f"{nama},{info}")
print("\n")