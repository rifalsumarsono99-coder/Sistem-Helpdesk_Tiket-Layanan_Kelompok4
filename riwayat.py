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


# ---------------------------------------------------------------------------
# Riwayat (Tahap 2). Dicetak baris demi baris saat traversal linked list,
# jadi riwayat tidak perlu disalin ke list lain. Lebar kolom tetap.
# ---------------------------------------------------------------------------

FORMAT_RIWAYAT = "{:<4} {:<19} {:<18} {:<10} {:<16} {:<17} {:<17}"


def cetak_header_riwayat():
    judul = FORMAT_RIWAYAT.format("No", "Waktu", "Aksi", "Kode", "Pelapor", "Nilai Lama", "Nilai Baru")
    print(judul)
    print("-" * len(judul))


def cetak_baris_riwayat(catatan):
    aksi = catatan["aksi"]
    if aksi == "UNDO":
        aksi = f"UNDO ({catatan['aksi_dibatalkan']})"
    print(FORMAT_RIWAYAT.format(
        catatan["no_urut"],
        catatan["waktu"],
        potong(aksi, 18),
        potong(catatan["kode_tiket"], 10),
        potong(catatan["nama_pelapor"], 16),
        potong(catatan["nilai_lama"], 17),
        potong(catatan["nilai_baru"], 17),
    ))


def cetak_ringkasan_riwayat(ringkasan):
    print(f"Ringkasan: TAMBAH {ringkasan['TAMBAH']} | "
          f"UBAH_STATUS {ringkasan['UBAH_STATUS']} | "
          f"HAPUS {ringkasan['HAPUS']} | "
          f"UNDO {ringkasan['UNDO']} | "
          f"TAMBAH_ANTREAN {ringkasan['TAMBAH_ANTREAN']} | "
          f"Total {ringkasan['total']}")


# ---------------------------------------------------------------------------
# Antrean laporan (Tahap 4)
# ---------------------------------------------------------------------------

def tampilkan_detail_laporan(laporan):
    print("-" * 45)
    print(f"No. Laporan   : {laporan['no_laporan']}")
    print(f"Nama Pelapor  : {laporan['nama_pelapor']}")
    print(f"Jenis Masalah : {laporan['jenis_masalah']}")
    print(f"Prioritas     : [{laporan['prioritas'].upper()}]")
    print(f"Deskripsi     : {laporan['deskripsi']}")
    print("-" * 45)


def tampilkan_tabel_antrean(isi_antrean):
    """isi_antrean: hasil Queue.to_list() (depan ke belakang)."""
    print(f"{'Posisi':<7} | {'No. Laporan':<11} | {'Nama Pelapor':<20} | Jenis Masalah")
    print("-" * 64)
    for posisi, laporan in enumerate(isi_antrean, start=1):
        print(f"{posisi:<7} | {laporan['no_laporan']:<11} | "
              f"{potong(laporan['nama_pelapor'], 20):<20} | {laporan['jenis_masalah']}")


# ---------------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------------

def tampilkan_menu():
    print("\n" + "=" * 50)
    print("   SISTEM HELPDESK / TIKET LAYANAN")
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
