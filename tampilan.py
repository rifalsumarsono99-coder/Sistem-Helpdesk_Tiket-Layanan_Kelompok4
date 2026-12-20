"""
tampilan.py
Fungsi-fungsi untuk menampilkan data di terminal (tidak mengubah data).
"""

KOLOM_TABEL = ["No", "Kode", "Nama Pelapor", "Jenis Masalah", "Prioritas", "Status"]


def potong(teks, lebar):
    """Potong teks yang terlalu panjang agar kolom tabel tetap rapi."""
    teks = str(teks)
    if len(teks) <= lebar:
        return teks
    return teks[:lebar - 3] + "..."


# ---------------------------------------------------------------------------
# Tiket (Tahap 1)
# ---------------------------------------------------------------------------

def tampilkan_tabel(daftar_tiket):
    """Cetak tabel tiket (tanpa kolom deskripsi), lebar kolom menyesuaikan isi."""
    baris_data = []
    for nomor, tiket in enumerate(daftar_tiket, start=1):
        baris_data.append([
            str(nomor),
            tiket["kode_tiket"],
            tiket["nama_pelapor"],
            tiket["jenis_masalah"],
            f"[{tiket['prioritas'].upper()}]",
            f"[{tiket['status'].upper()}]",
        ])

    lebar = []
    for indeks, judul in enumerate(KOLOM_TABEL):
        lebar_isi = [len(baris[indeks]) for baris in baris_data]
        lebar.append(max([len(judul)] + lebar_isi))

    def format_baris(isi):
        return " | ".join(teks.ljust(lebar[i]) for i, teks in enumerate(isi))

    garis = "-+-".join("-" * w for w in lebar)
    print(format_baris(KOLOM_TABEL))
    print(garis)
    for baris in baris_data:
        print(format_baris(baris))
    print(garis)


def tampilkan_ringkasan(ringkasan):
    print(f"Total tiket: {ringkasan['total']} | "
          f"Menunggu: {ringkasan['Menunggu']} | "
          f"Diproses: {ringkasan['Diproses']} | "
          f"Selesai: {ringkasan['Selesai']}")


def tampilkan_detail(tiket):
    """Detail lengkap satu tiket (termasuk deskripsi)."""
    print("-" * 45)
    print(f"Kode Tiket    : {tiket['kode_tiket']}")
    print(f"Nama Pelapor  : {tiket['nama_pelapor']}")
    print(f"Jenis Masalah : {tiket['jenis_masalah']}")
    print(f"Deskripsi     : {tiket['deskripsi']}")
    print(f"Prioritas     : [{tiket['prioritas'].upper()}]")
    print(f"Status        : [{tiket['status'].upper()}]")
    print("-" * 45)


def tampilkan_menu():
    print("\n" + "=" * 50)
    print("   SISTEM HELPDESK / TIKET LAYANAN")
feat/tampilan.py
    print("=" * 50)
    print("--- Tiket ---")
    print(" 1. Tambah tiket baru")
    print(" 2. Tampilkan semua tiket")
    print(" 3. Cari tiket")
    print(" 4. Update status tiket")
    print(" 5. Filter tiket berdasarkan jenis masalah")
    print(" 6. Hapus tiket")
    print("--- Riwayat ---")
    print(" 7. Tampilkan seluruh riwayat")
    print(" 8. Riwayat per tiket")
    print(" 9. Riwayat terbaru (N terakhir)")
    print("--- Undo ---")
    print("10. Undo aksi terakhir")
    print("11. Lihat aksi terakhir")
    print("--- Antrean Laporan ---")
    print("12. Laporkan masalah (masuk antrean)")
    print("13. Catat laporan berikutnya menjadi tiket")
    print("14. Lihat antrean laporan")
    print("--- Lainnya ---")
    print("15. Muat data contoh (untuk demo)")
    print(" 0. Keluar")
    print("=" * 45)
    print("1. Tambah tiket baru")
    print("2. Tampilkan semua tiket")
    print("3. Cari tiket")
    print("4. Update status tiket")
    print("5. Filter tiket berdasarkan jenis masalah")
    print("6. Hapus tiket")
    print("7. Muat data contoh (untuk demo)")
    print("0. Keluar")
develop
