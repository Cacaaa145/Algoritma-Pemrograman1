print("Luas Persegi Panjang\n")
# rumus = panjang * lebar
def luas_PersegiPanjang(panjang,lebar):
    hasil = panjang * lebar
    return hasil
p = int(input("Masukkan panjang: "))
l = int(input("Masukkan lebar\t: "))
luas = luas_PersegiPanjang(p,l)
print(f"Luas Persegi Panjang tersebut adalah {luas}\n")
print("Volume Balok\n")
#rumus = panjang * lebar * tinggi
def volume_Balok(panjang,lebar,tinggi):
    hasil = panjang*lebar*tinggi
    return hasil
p = int(input("Masukkan panjang : ")) 
l = int(input("Masukkan lebar\t: "))
t = int(input("Masukkan tinggi\t: "))
volume = volume_Balok(p,l,t)
print(f"Volume balok tersebut adalah {volume}\n")
print("Luas Lingkaran")
#rumus = phi* r**2
import math
def luas_Lingkaran(jari_jari):
    hasil = math.pi * (jari_jari**2)
    return hasil
j = float(input("Masukkan jari_jari nya : ")) 
luas_lingkar = luas_Lingkaran(j)
print(f"Luas dari lingkaran tersebut adalah {luas_lingkar}\n")
print("Volume Bola")
def volume_Bola(jari_jari):
    hasil = 4/3 * math.pi * (jari_jari**3)
    return hasil
j = float(input("Masukkan jari_jari nya : ")) 
volume_bola = volume_Bola(j)
print(f"Volume bola tersebut adalah {volume_bola}\n")
