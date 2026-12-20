"""
tiket.py
Modul logika data tiket (Tahap 1: Array of Struct).

Satu tiket = satu dict, seluruh tiket disimpan dalam list (daftar_tiket).
Modul ini hanya berisi logika data dan validasi, tanpa print/input.

Fungsi-fungsi "inti" di sini (buat_dan_tambah_tiket, hapus_tiket,
sisipkan_tiket, ubah_status_ke, perbarui_status) HANYA mengubah data.
Pencatatan riwayat (Tahap 2) dan perekaman undo (Tahap 3) dilakukan
oleh pemanggilnya, supaya Undo dan Antrean bisa memakai fungsi inti
yang sama tanpa memicu pencatatan ganda.
"""

JENIS_MASALAH_VALID = ("Hardware", "Software", "Jaringan", "Lainnya")
PRIORITAS_VALID = ("Rendah", "Sedang", "Tinggi")
ALUR_STATUS = ("Menunggu", "Diproses", "Selesai")  # satu arah, tidak bisa mundur


# ---------------------------------------------------------------------------
# Validasi input. Semua fungsi mengembalikan (nilai_bersih, pesan_error).
# Jika valid, pesan_error bernilai None.
# ---------------------------------------------------------------------------

def teks_pilihan(pilihan_valid):
    """('A','B','C') -> 'A, B, atau C'"""
    return ", ".join(pilihan_valid[:-1]) + ", atau " + pilihan_valid[-1]


def normalisasi_pilihan(teks, pilihan_valid):
    """Cocokkan teks (tidak case sensitive) ke salah satu pilihan valid.
    Mengembalikan versi baku (huruf kapital di awal) atau None jika tidak cocok."""
    teks = teks.strip().lower()
    for pilihan in pilihan_valid:
        if pilihan.lower() == teks:
            return pilihan
    return None


def validasi_tidak_kosong(teks, nama_field):
    teks = teks.strip()
    if teks == "":
        return None, f"{nama_field} tidak boleh kosong."
    return teks, None


def validasi_kode_baru(daftar_tiket, teks):
    """Kode harus tidak kosong dan belum dipakai tiket lain di daftar saat ini."""
    kode, error = validasi_tidak_kosong(teks, "Kode tiket")
    if error:
        return None, error
    if cari_tiket_by_kode(daftar_tiket, kode) is not None:
        return None, f"Kode tiket '{kode}' sudah digunakan. Gunakan kode lain."
    return kode, None


def validasi_jenis_masalah(teks):
    jenis = normalisasi_pilihan(teks, JENIS_MASALAH_VALID)
    if jenis is None:
        return None, f"Jenis masalah hanya boleh diisi {teks_pilihan(JENIS_MASALAH_VALID)}."
    return jenis, None


def validasi_prioritas(teks):
    prioritas = normalisasi_pilihan(teks, PRIORITAS_VALID)
    if prioritas is None:
        return None, f"Prioritas hanya boleh diisi {teks_pilihan(PRIORITAS_VALID)}."
    return prioritas, None


# ---------------------------------------------------------------------------
# Operasi data (fungsi inti: hanya mengubah data)
# ---------------------------------------------------------------------------

def buat_tiket(kode, nama_pelapor, jenis_masalah, deskripsi, prioritas):
    """Membuat satu struct tiket. Status awal selalu 'Menunggu'."""
    return {
        "kode_tiket": kode,
        "nama_pelapor": nama_pelapor,
        "jenis_masalah": jenis_masalah,
        "deskripsi": deskripsi,
        "prioritas": prioritas,
        "status": ALUR_STATUS[0],
    }


def buat_dan_tambah_tiket(daftar_tiket, kode, nama_pelapor, jenis_masalah,
                          deskripsi, prioritas):
    """FUNGSI INTI penambah tiket (dipakai F1, Undo, dan Q3 Antrean)."""
    tiket = buat_tiket(kode, nama_pelapor, jenis_masalah, deskripsi, prioritas)
    daftar_tiket.append(tiket)
    return tiket


def sisipkan_tiket(daftar_tiket, posisi, tiket):
    """Menyisipkan tiket kembali di posisi semula (dipakai Undo HAPUS)."""
    daftar_tiket.insert(posisi, tiket)


def cari_tiket_by_kode(daftar_tiket, kode):
    """Exact match. Mengembalikan 1 tiket atau None."""
    for tiket in daftar_tiket:
        if tiket["kode_tiket"] == kode.strip():
            return tiket
    return None


def cari_tiket_by_nama(daftar_tiket, kata_kunci):
    """Partial match, tidak case sensitive. Mengembalikan list (bisa kosong)."""
    kata = kata_kunci.strip().lower()
    hasil = []
    for tiket in daftar_tiket:
        if kata in tiket["nama_pelapor"].lower():
            hasil.append(tiket)
    return hasil


def filter_tiket_by_jenis(daftar_tiket, jenis_masalah):
    hasil = []
    for tiket in daftar_tiket:
        if tiket["jenis_masalah"] == jenis_masalah:
            hasil.append(tiket)
    return hasil


def hitung_ringkasan(daftar_tiket):
    """Mengembalikan dict: total dan jumlah per status."""
    ringkasan = {"total": len(daftar_tiket)}
    for status in ALUR_STATUS:
        ringkasan[status] = 0
    for tiket in daftar_tiket:
        ringkasan[tiket["status"]] += 1
    return ringkasan


def status_berikutnya(status_sekarang):
    """Menentukan status selanjutnya. None jika sudah 'Selesai'."""
    posisi = ALUR_STATUS.index(status_sekarang)
    if posisi == len(ALUR_STATUS) - 1:
        return None
    return ALUR_STATUS[posisi + 1]


def perbarui_status(tiket):
    """FUNGSI INTI F4: memajukan status satu langkah. Mengembalikan (lama, baru)."""
    status_lama = tiket["status"]
    status_baru = status_berikutnya(status_lama)
    tiket["status"] = status_baru
    return status_lama, status_baru


def ubah_status_ke(tiket, status_baru):
    """FUNGSI INTI untuk Undo: menetapkan status langsung ke nilai tertentu."""
    tiket["status"] = status_baru


def hapus_tiket(daftar_tiket, tiket):
    """FUNGSI INTI F6: mengeluarkan tiket dari daftar.
    Mengembalikan posisi (indeks) tiket sebelum dihapus, untuk keperluan Undo."""
    for posisi, kandidat in enumerate(daftar_tiket):
        if kandidat is tiket:
            del daftar_tiket[posisi]
            return posisi
    return None


def ringkasan_tiket(tiket):
    """Contoh: 'Hardware; Sedang' (jenis masalah; prioritas)."""
    return f"{tiket['jenis_masalah']}; {tiket['prioritas']}"


def buat_data_contoh():
    """Data contoh untuk demo/pengujian: list of (kode, nama, jenis, deskripsi, prioritas)."""
    return [
        ("TKT001", "Andi Wijaya", "Hardware", "Laptop tidak bisa menyala", "Tinggi"),
        ("TKT002", "Andi Saputra", "Jaringan", "Wi-Fi ruang dosen putus", "Sedang"),
        ("TKT003", "Siti Rahma", "Software", "Aplikasi SIAKAD tidak bisa dibuka", "Rendah"),
        ("TKT004", "Budi Santoso", "Lainnya", "Akun email terkunci", "Sedang"),
    ]