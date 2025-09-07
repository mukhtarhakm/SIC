# =========================
# utils.py
# Modul fungsi matematika
# =========================
import math

def validate_number(prompt):
    """Meminta input angka dengan validasi."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Input tidak valid! Masukkan angka saja.")

def tambah(a, b):
    """Menjumlahkan dua angka."""
    return a + b

def kurang(a, b):
    """Mengurangi dua angka."""
    return a - b

def kali(a, b):
    """Mengalikan dua angka."""
    return a * b

def bagi(a, b):
    """Membagi dua angka. Tangani pembagian nol."""
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan."
    return a / b

def modulus(a, b):
    """Mengambil sisa bagi dua angka."""
    if b == 0:
        return "Error: Modulus dengan nol tidak diperbolehkan."
    return a % b

def pangkat(a, b):
    """Memangkatkan angka a dengan b."""
    return a ** b

def rata_rata(*args):
    """Menghitung rata-rata dari sekumpulan angka."""
    if len(args) == 0:
        return 0
    return sum(args) / len(args)

def akar_kuadrat(a):
    return math.sqrt(a) if a >= 0 else "❌ Error: Akar dari bilangan negatif"

def nilai_mutlak(a):
    return abs(a)

def nilai_maksimum(a, b):
    return max(a, b)

def nilai_minimum(a, b):
    return min(a, b)

def konversi_suhu(nilai, dari, ke):
    """
    Fungsi konversi suhu antara Celsius (C), Fahrenheit (F), dan Kelvin (K).
    """

    # Ubah ke huruf kecil biar gak case sensitive
    dari = dari.lower()
    ke = ke.lower()

    # Validasi satuan
    if dari not in ["c", "f", "k"] or ke not in ["c", "f", "k"]:
        return "Error: Satuan tidak valid! Gunakan 'C', 'F', atau 'K'."

    # Pastikan nilai bisa diubah ke float
    try:
        nilai = float(nilai)
    except:
        return "Error: Nilai suhu harus berupa angka."

    # Validasi Kelvin
    if dari == "k" and nilai < 0:
        return "Error: Suhu Kelvin tidak boleh negatif."

    # Kalau satuan sama, tidak perlu konversi
    if dari == ke:
        return nilai

    # Konversi ke Celsius
    if dari == "c":
        celsius = nilai
    elif dari == "f":
        celsius = (nilai - 32) * 5/9
    elif dari == "k":
        celsius = nilai - 273.15

    # Dari Celsius ke tujuan
    if ke == "c":
        hasil = celsius
    elif ke == "f":
        hasil = (celsius * 9/5) + 32
    elif ke == "k":
        hasil = celsius + 273.15

    # Validasi hasil Kelvin
    if ke == "k" and hasil < 0:
        return "Error: Hasil konversi tidak valid (Kelvin < 0)."

    return hasil
