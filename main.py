
"""
main.py
Entry point sistem Helpdesk (Tahap 1-4).
Jalankan dengan: python main.py

Pembagian modul:
  tiket.py    - data & validasi tiket (Array of Struct)
  riwayat.py  - riwayat penanganan (Doubly Linked List)
  undoh.py    - undo perubahan (Stack)
  antrean.py  - antrean laporan masuk (Queue)
  tampilan.py - semua pencetakan ke terminal
"""

import tiket as t
import tampilan
import riwayat
import undoh
import antrean

# Seluruh data tiket disimpan di list ini.
# Data hilang saat program ditutup.
daftar_tiket = []


# ---------------------------------------------------------------------------
# Helper input
# ---------------------------------------------------------------------------

def minta_input_valid(prompt, fungsi_validasi):
    """Ulangi pertanyaan sampai input lolos validasi."""
    while True:
        nilai, pesan_error = fungsi_validasi(input(prompt))
        if pesan_error is None:
            return nilai
        print(f"  [!] {pesan_error}")


def minta_konfirmasi(prompt):
    """Mengembalikan True untuk y dan False untuk n."""
    while True:
        jawaban = input(prompt).strip().lower()
        if jawaban == "y":
            return True
        if jawaban == "n":
            return False
        print("  [!] Masukkan 'y' atau 'n'.")


def validasi_nama(teks):
    return t.validasi_tidak_kosong(teks, "Nama pelapor")


def validasi_deskripsi(teks):
    return t.validasi_tidak_kosong(teks, "Deskripsi")


def validasi_kata_kunci(teks):
    return t.validasi_tidak_kosong(teks, "Kata kunci")


# ---------------------------------------------------------------------------
# Aksi yang mengubah data: tiket + riwayat + undoh
# ---------------------------------------------------------------------------

def tambah_tiket_tercatat(kode, nama, jenis, deskripsi, prioritas):
    tiket = t.buat_dan_tambah_tiket(
        daftar_tiket, kode, nama, jenis, deskripsi, prioritas
    )
    riwayat.catat_riwayat(
        "TAMBAH", kode, nama, "-", t.ringkasan_tiket(tiket)
    )
    undoh.rekam_undo("TAMBAH", kode, "-")
    return tiket


# ---------------------------------------------------------------------------
# Tahap 1: Fitur F1 - F6
# ---------------------------------------------------------------------------

def menu_tambah_tiket():
    print("\n--- Tambah Tiket Baru ---")
    kode = minta_input_valid(
        "Kode tiket      : ",
        lambda x: t.validasi_kode_baru(daftar_tiket, x)
    )
    nama = minta_input_valid("Nama pelapor    : ", validasi_nama)

    print(f"Pilihan jenis masalah: {', '.join(t.JENIS_MASALAH_VALID)}")
    jenis = minta_input_valid(
        "Jenis masalah   : ", t.validasi_jenis_masalah
    )

    deskripsi = minta_input_valid(
        "Deskripsi       : ", validasi_deskripsi
    )

    print(f"Pilihan prioritas: {', '.join(t.PRIORITAS_VALID)}")
    prioritas = minta_input_valid(
        "Prioritas       : ", t.validasi_prioritas
    )

    tambah_tiket_tercatat(kode, nama, jenis, deskripsi, prioritas)
    print(f"\nTiket {kode} dari {nama} berhasil dicatat.")


def menu_tampilkan_semua():
    print("\n--- Daftar Semua Tiket ---")
    if not daftar_tiket:
        print("Belum ada tiket dalam sistem.")
        return

    tampilan.tampilkan_tabel(daftar_tiket)
    tampilan.tampilkan_ringkasan(t.hitung_ringkasan(daftar_tiket))


def menu_cari_tiket():
    print("\n--- Cari Tiket ---")
    print("1. Berdasarkan kode tiket")
    print("2. Berdasarkan nama pelapor")

    mode = ""
    while mode not in ("1", "2"):
        mode = input("Pilih mode (1/2): ").strip()
        if mode not in ("1", "2"):
            print("  [!] Pilih 1 atau 2.")

    kata_kunci = minta_input_valid(
        "Kata kunci: ", validasi_kata_kunci
    )

    if mode == "1":
        hasil = t.cari_tiket_by_kode(daftar_tiket, kata_kunci)
        if hasil is None:
            print(f"Tiket dengan kode '{kata_kunci}' tidak ditemukan.")
        else:
            tampilan.tampilkan_detail(hasil)
    else:
        hasil = t.cari_tiket_by_nama(daftar_tiket, kata_kunci)
        if not hasil:
            print(f"Tiket dengan nama pelapor '{kata_kunci}' tidak ditemukan.")
        else:
            print(f"\nDitemukan {len(hasil)} tiket.")
            tampilan.tampilkan_tabel(hasil)


def menu_update_status():
    print("\n--- Update Status Tiket ---")
    kode = input("Kode tiket: ").strip()
    tiket = t.cari_tiket_by_kode(daftar_tiket, kode)

    if tiket is None:
        print(f"Tiket dengan kode '{kode}' tidak ditemukan.")
        return

    status_baru = t.status_berikutnya(tiket["status"])
    if status_baru is None:
        print(
            f"Tiket {kode} sudah berstatus Selesai "
            "dan tidak dapat diperbarui lagi."
        )
        return

    print(f"Kode tiket       : {tiket['kode_tiket']}")
    print(f"Nama pelapor     : {tiket['nama_pelapor']}")
    print(f"Status saat ini  : {tiket['status']}")
    print(f"Status berikutnya: {status_baru}")

    if minta_konfirmasi("Lanjutkan perubahan status? (y/n): "):
        status_lama, status_baru = t.perbarui_status(tiket)
        riwayat.catat_riwayat(
            "UBAH_STATUS", kode, tiket["nama_pelapor"],
            status_lama, status_baru
        )
        undoh.rekam_undo("UBAH_STATUS", kode, status_lama)
        print(
            f"Status tiket {kode} berhasil diperbarui: "
            f"{status_lama} menjadi {status_baru}."
        )
    else:
        print("Perubahan status dibatalkan.")


def menu_filter_jenis():
    print("\n--- Filter Tiket Berdasarkan Jenis Masalah ---")
    print(f"Pilihan: {', '.join(t.JENIS_MASALAH_VALID)}")

    jenis = minta_input_valid(
        "Jenis masalah: ", t.validasi_jenis_masalah
    )

    hasil = t.filter_tiket_by_jenis(daftar_tiket, jenis)
    if not hasil:
        print(
            f"Tidak ada tiket dengan jenis masalah '{jenis}' dalam sistem."
        )
        return

    print(
        f"\nMenampilkan tiket jenis masalah: {jenis} "
        f"({len(hasil)} tiket ditemukan)."
    )
    tampilan.tampilkan_tabel(hasil)


def menu_hapus_tiket():
    print("\n--- Hapus Tiket ---")
    kode = input("Kode tiket: ").strip()
    tiket = t.cari_tiket_by_kode(daftar_tiket, kode)

    if tiket is None:
        print(f"Tiket dengan kode '{kode}' tidak ditemukan.")
        return

    if tiket["status"] != "Selesai":
        print(
            f"Tiket {kode} tidak dapat dihapus karena masih berstatus "
            f"{tiket['status']}. Selesaikan penanganan tiket terlebih dahulu."
        )
        return

    tampilan.tampilkan_detail(tiket)

    if minta_konfirmasi("Yakin ingin menghapus tiket ini? (y/n): "):
        salinan = tiket.copy()
        posisi = t.hapus_tiket(daftar_tiket, tiket)

        riwayat.catat_riwayat(
            "HAPUS", kode, salinan["nama_pelapor"],
            t.ringkasan_tiket(salinan), "-"
        )
        undoh.rekam_undo("HAPUS", kode, salinan, posisi)

        print(
            f"Tiket {kode} dari {salinan['nama_pelapor']} "
            "berhasil dihapus dari sistem."
        )
    else:
        print("Penghapusan dibatalkan.")


# ---------------------------------------------------------------------------
# Tahap 2: Riwayat (R2 - R4)
# ---------------------------------------------------------------------------

def menu_riwayat_semua():
    print("\n--- Seluruh Riwayat ---")

    if riwayat.daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    tampilan.cetak_header_riwayat()

    for catatan in riwayat.daftar_riwayat.iter_maju():
        tampilan.cetak_baris_riwayat(catatan)

    tampilan.cetak_ringkasan_riwayat(
        riwayat.hitung_ringkasan_aksi()
    )


def menu_riwayat_per_tiket():
    print("\n--- Riwayat per Tiket ---")

    kode = minta_input_valid(
        "Kode tiket: ",
        lambda x: t.validasi_tidak_kosong(x, "Kode tiket")
    )

    jumlah = riwayat.hitung_riwayat_tiket(kode)

    if jumlah == 0:
        print(f"Tidak ada riwayat untuk tiket dengan kode '{kode}'.")
        return

    print(f"Menampilkan {jumlah} riwayat untuk tiket {kode}.")
    tampilan.cetak_header_riwayat()

    for catatan in riwayat.iter_riwayat_tiket(kode):
        tampilan.cetak_baris_riwayat(catatan)


def menu_riwayat_terbaru():
    print("\n--- Riwayat Terbaru ---")

    jumlah_diminta = minta_input_valid(
        "Jumlah catatan yang ditampilkan (N): ",
        riwayat.validasi_jumlah
    )

    if riwayat.daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    jumlah_tampil = min(
        jumlah_diminta, riwayat.daftar_riwayat.ukuran()
    )

    print(f"Menampilkan {jumlah_tampil} riwayat terbaru.")
    tampilan.cetak_header_riwayat()

    for catatan in riwayat.daftar_riwayat.iter_mundur(jumlah_diminta):
        tampilan.cetak_baris_riwayat(catatan)


# ---------------------------------------------------------------------------
# Tahap 3: Undo (U3, U5)
# ---------------------------------------------------------------------------

def menu_undo():
    print("\n--- Undo Aksi Terakhir ---")
    _, pesan = undoh.undo_terakhir(daftar_tiket)
    print(pesan)


def menu_lihat_aksi_terakhir():
    print("\n--- Lihat Aksi Terakhir ---")

    deskripsi = undoh.deskripsi_aksi_teratas()

    if deskripsi is None:
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    print(f"Aksi yang bisa dibatalkan: {undoh.jumlah_aksi_undo()}")
    print(f"Aksi terakhir: {deskripsi}")


# ---------------------------------------------------------------------------
# Tahap 4: Antrean laporan
# ---------------------------------------------------------------------------

def menu_laporkan_masalah():
    print("\n--- Laporkan Masalah (Masuk Antrean) ---")

    nama = minta_input_valid("Nama pelapor  : ", validasi_nama)

    print(f"Pilihan jenis masalah: {', '.join(t.JENIS_MASALAH_VALID)}")
    jenis = minta_input_valid(
        "Jenis masalah : ", t.validasi_jenis_masalah
    )

    deskripsi = minta_input_valid(
        "Deskripsi     : ", validasi_deskripsi
    )

    print(f"Pilihan prioritas: {', '.join(t.PRIORITAS_VALID)}")
    prioritas = minta_input_valid(
        "Prioritas     : ", t.validasi_prioritas
    )

    laporan, posisi = antrean.laporkan_masalah(
        nama, jenis, deskripsi, prioritas
    )

    print(
        f"Laporan dari {nama} masuk antrean "
        f"(no. laporan {laporan['no_laporan']}, "
        f"prioritas {prioritas}, posisi {posisi} "
        f"di antrean {prioritas})."
    )


def minta_kode_tiket_baru():
    """Meminta kode tiket baru atau membatalkan proses."""

    while True:
        teks = input(
            "Kode tiket baru (ketik 'batal' untuk kembali): "
        ).strip()

        if teks.lower() == "batal":
            return None

        kode, pesan_error = t.validasi_kode_baru(
            daftar_tiket, teks
        )

        if pesan_error is None:
            return kode

        print(f"  [!] {pesan_error}")


def menu_catat_laporan_berikutnya():
    print("\n--- Catat Laporan Berikutnya Menjadi Tiket ---")

    laporan = antrean.lihat_laporan_berikutnya()

    if laporan is None:
        print("Tidak ada laporan dalam antrean.")
        return

    print("Laporan berikutnya:")
    tampilan.tampilkan_detail_laporan(laporan)

    nama = laporan["nama_pelapor"]

    pilihan = ""
    while pilihan not in ("y", "t", "n"):
        pilihan = input(
            "y = catat sebagai tiket | "
            "t = laporan dibatalkan | n = kembali: "
        ).strip().lower()

        if pilihan not in ("y", "t", "n"):
            print("  [!] Masukkan 'y', 't', atau 'n'.")

    if pilihan == "n":
        print(
            f"Proses dibatalkan. Laporan dari {nama} "
            "tetap menjadi yang berikutnya."
        )

    elif pilihan == "t":
        antrean.keluarkan_laporan_berikutnya()
        print(
            f"Laporan dari {nama} dikeluarkan dari antrean (dibatalkan)."
        )

    else:
        kode = minta_kode_tiket_baru()

        if kode is None:
            print(
                f"Proses dibatalkan. Laporan dari {nama} "
                "tetap menjadi yang berikutnya."
            )
            return

        antrean.catat_laporan_menjadi_tiket(
            daftar_tiket, kode
        )

        print(
            f"Laporan dari {nama} dicatat sebagai tiket "
            f"{kode} berstatus Menunggu."
        )


def menu_lihat_antrean():
    print("\n--- Antrean Laporan ---")

    prioritas_depan = antrean.prioritas_berikutnya()

    if prioritas_depan is None:
        print("Belum ada laporan dalam antrean.")
        return

    for prioritas in antrean.URUTAN_PRIORITAS:
        antrean_prioritas = antrean.antrean_laporan[prioritas]

        if antrean_prioritas.is_empty():
            continue

        print(
            f"\nAntrean prioritas {prioritas} "
            f"({antrean_prioritas.size()} laporan)"
        )

        tampilan.tampilkan_tabel_antrean(
            antrean_prioritas.to_list()
        )

    berikutnya = antrean.lihat_laporan_berikutnya()

    print(
        f"\nBerikutnya: no. laporan {berikutnya['no_laporan']} "
        f"dari {berikutnya['nama_pelapor']} "
        f"(prioritas {prioritas_depan})."
    )


# ---------------------------------------------------------------------------
# Data contoh (demo)
# ---------------------------------------------------------------------------

def menu_muat_data_contoh():
    """Memuat data contoh melalui proses pencatatan yang sama."""

    ditambah = 0

    for kode, nama, jenis, deskripsi, prioritas in t.buat_data_contoh():
        if t.cari_tiket_by_kode(daftar_tiket, kode) is None:
            tambah_tiket_tercatat(
                kode, nama, jenis, deskripsi, prioritas
            )
            ditambah += 1

    print(f"{ditambah} data contoh dimuat.")


# ---------------------------------------------------------------------------
# Program utama
# ---------------------------------------------------------------------------

def main():
    aksi_menu = {
        "1": menu_tambah_tiket,
        "2": menu_tampilkan_semua,
        "3": menu_cari_tiket,
        "4": menu_update_status,
        "5": menu_filter_jenis,
        "6": menu_hapus_tiket,
        "7": menu_riwayat_semua,
        "8": menu_riwayat_per_tiket,
        "9": menu_riwayat_terbaru,
        "10": menu_undo,
        "11": menu_lihat_aksi_terakhir,
        "12": menu_laporkan_masalah,
        "13": menu_catat_laporan_berikutnya,
        "14": menu_lihat_antrean,
        "15": menu_muat_data_contoh,
    }

    while True:
        tampilan.tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            print("Terima kasih. Program selesai.")
            break

        elif pilihan in aksi_menu:
            aksi_menu[pilihan]()

        else:
            print("Pilihan tidak valid. Masukkan angka 0-15.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
