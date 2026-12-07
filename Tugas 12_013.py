"""
Tugas Praktikum Week 12 - File I/O: Reading and Writing Text Files
Mata Kuliah : AI104
Deskripsi   : Program CLI untuk menyimpan dan membaca data nilai mahasiswa
              pada file teks data_nilai.txt dengan format CSV: NIM,Nama,Nilai

Fitur:
  1. Tambah Data  -> validasi input, cek NIM ganda, simpan dengan mode 'a'
  2. Lihat Data   -> baca baris per baris, tabel rapi, statistik nilai
  3. Keluar
"""

NAMA_FILE = "data_nilai.txt"
LEBAR_TABEL = 62

# ---------------------------------------------------------------------------
# Fungsi bantu
# ---------------------------------------------------------------------------
def konversi_huruf(nilai):
    """Mengubah nilai angka (0-100) menjadi nilai huruf."""
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    elif nilai >= 40:
        return "D"
    return "E"

def nim_sudah_ada(nim):
    """Mengecek apakah NIM sudah tersimpan di file. File belum ada -> False."""
    try:
        with open(NAMA_FILE, "r") as file:
            for baris in file:
                bagian = baris.strip().split(",")
                if bagian[0] == nim:
                    return True
    except FileNotFoundError:
        pass
    return False

def input_tidak_kosong(pesan):
    """Meminta input teks sampai pengguna mengisi sesuatu."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  ! Input tidak boleh kosong.")

# ---------------------------------------------------------------------------
# Fitur 1: Tambah Data
# ---------------------------------------------------------------------------
def tambah_data():
    print("\n--- TAMBAH DATA ---")

    # NIM: tidak kosong, hanya angka, belum terdaftar
    while True:
        nim = input_tidak_kosong("Masukkan NIM   : ")
        if not nim.isdigit():
            print("  ! NIM hanya boleh berisi angka.")
        elif nim_sudah_ada(nim):
            print(f"  ! NIM {nim} sudah terdaftar di file.")
        else:
            break

    # Nama: koma diganti spasi agar tidak merusak format CSV
    nama = input_tidak_kosong("Masukkan Nama  : ").replace(",", " ")

    # Nilai: harus angka (try-except ValueError) dan berada pada 0-100
    while True:
        try:
            nilai = float(input("Masukkan Nilai : ").strip())
            if not 0 <= nilai <= 100:
                print("  ! Nilai harus berada di antara 0 sampai 100.")
                continue
            break
        except ValueError:
            print("  ! Nilai harus berupa angka (contoh: 85 atau 87.5).")

    # Mode 'a' (append) agar data lama tidak hilang
    try:
        with open(NAMA_FILE, "a") as file:
            file.write(f"{nim},{nama},{nilai}\n")
        print(f"  Data {nama} ({nim}) berhasil disimpan ke {NAMA_FILE}.")
    except OSError as error:
        print(f"  ! Gagal menyimpan data: {error}")

# ---------------------------------------------------------------------------
# Fitur 2: Lihat Data
# ---------------------------------------------------------------------------
def lihat_data():
    print("\n--- LIHAT DATA ---")

    daftar = []      # menampung data valid untuk statistik
    baris_rusak = 0  # jumlah baris yang formatnya salah

    try:
        with open(NAMA_FILE, "r") as file:
            for nomor, baris in enumerate(file, start=1):
                baris = baris.strip()
                if baris == "":
                    continue
                bagian = baris.split(",")
                if len(bagian) != 3:
                    baris_rusak += 1
                    print(f"  (baris {nomor} dilewati: format salah)")
                    continue
                nim, nama, nilai = bagian
                try:
                    daftar.append((nim, nama, float(nilai)))
                except ValueError:
                    baris_rusak += 1
                    print(f"  (baris {nomor} dilewati: nilai bukan angka)")
    except FileNotFoundError:
        print("File data_nilai.txt belum ada. Silakan tambah data dahulu (menu 1).")
        return

    if not daftar:
        print("File masih kosong, belum ada data yang bisa ditampilkan.")
        return

    # Tabel
    garis = "=" * LEBAR_TABEL
    print(garis)
    print(f"{'No':<4}{'NIM':<14}{'Nama':<26}{'Nilai':>10}{'Huruf':>8}")
    print(garis)
    for no, (nim, nama, nilai) in enumerate(daftar, start=1):
        print(f"{no:<4}{nim:<14}{nama:<26}{nilai:>10.2f}{konversi_huruf(nilai):>8}")
    print(garis)

    # Statistik
    semua_nilai = [n for _, _, n in daftar]
    rata_rata = sum(semua_nilai) / len(semua_nilai)
    tertinggi = max(daftar, key=lambda d: d[2])
    terendah = min(daftar, key=lambda d: d[2])

    print(f"Jumlah mahasiswa : {len(daftar)}")
    print(f"Rata-rata nilai  : {rata_rata:.2f} ({konversi_huruf(rata_rata)})")
    print(f"Nilai tertinggi  : {tertinggi[2]:.2f} - {tertinggi[1]}")
    print(f"Nilai terendah   : {terendah[2]:.2f} - {terendah[1]}")
    if baris_rusak:
        print(f"Baris dilewati   : {baris_rusak}")

# ---------------------------------------------------------------------------
# Menu utama
# ---------------------------------------------------------------------------
def main():
    while True:
        print("\n========== MENU UTAMA ==========")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")
        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak valid, masukkan angka 1, 2, atau 3.")

if __name__ == "__main__":
    main()