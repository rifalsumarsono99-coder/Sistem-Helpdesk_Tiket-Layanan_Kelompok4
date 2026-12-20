"""
antrean.py
Tahap 4: Antrean laporan masuk dengan Queue (FIFO) buatan sendiri.

Tiga Queue, satu per prioritas (Tinggi, Sedang, Rendah). Setiap Queue tetap
FIFO murni; prioritas diselesaikan dengan MEMILIH antrean mana yang dilayani
dulu (lihat prioritas_berikutnya), bukan dengan mengurutkan antrean.

Arah import: antrean.py boleh memakai tiket, riwayat, undo.
Modul-modul itu TIDAK boleh meng-import antrean (menghindari import melingkar).
"""

from collections import deque

import tiket as t
import riwayat
import undo

URUTAN_PRIORITAS = ("Tinggi", "Sedang", "Rendah")


class Queue:
    """Queue berbasis deque (FIFO). O(1) untuk enqueue dan dequeue."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        """Keluarkan elemen depan. None jika kosong (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        """Lihat elemen depan tanpa mengeluarkannya. None jika kosong."""
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):
        """Salinan isi antrean (depan ke belakang), HANYA untuk tampilan."""
        return list(self._data)


# Tiga antrean prioritas, dibuat sejak program dimulai
antrean_laporan = {prioritas: Queue() for prioritas in URUTAN_PRIORITAS}

_no_laporan_terakhir = 0   # penomoran laporan seluruh sistem, tidak dipakai ulang


def prioritas_berikutnya():
    """Prioritas tertinggi yang antreannya tidak kosong, atau None jika semua kosong.
    Dipakai bersama oleh Q3 dan Q5."""
    for prioritas in URUTAN_PRIORITAS:
        if not antrean_laporan[prioritas].is_empty():
            return prioritas
    return None


def lihat_laporan_berikutnya():
    """Mengembalikan laporan terdepan (tanpa mengeluarkannya) atau None."""
    prioritas = prioritas_berikutnya()
    if prioritas is None:
        return None
    return antrean_laporan[prioritas].front()


def laporkan_masalah(nama_pelapor, jenis_masalah, deskripsi, prioritas):
    """Q2: memasukkan laporan (yang sudah tervalidasi) ke antrean sesuai prioritas.
    Mengembalikan (laporan, posisi_di_antrean). Tidak menyentuh undo/riwayat."""
    global _no_laporan_terakhir
    _no_laporan_terakhir += 1
    laporan = {
        "no_laporan": _no_laporan_terakhir,
        "nama_pelapor": nama_pelapor,
        "jenis_masalah": jenis_masalah,
        "deskripsi": deskripsi,
        "prioritas": prioritas,
    }
    antrean_laporan[prioritas].enqueue(laporan)
    return laporan, antrean_laporan[prioritas].size()


def keluarkan_laporan_berikutnya():
    """Q3 pilihan t: mengeluarkan laporan terdepan tanpa membuat tiket."""
    prioritas = prioritas_berikutnya()
    if prioritas is None:
        return None
    return antrean_laporan[prioritas].dequeue()


def catat_laporan_menjadi_tiket(daftar_tiket, kode_tiket):
    """Q3 pilihan y + Q4. PANGGIL HANYA SETELAH kode_tiket lolos validasi.

    1. dequeue() laporan berikutnya
    2. buat tiket lewat fungsi INTI (bukan F1 -> tidak merekam undo / riwayat TAMBAH)
    3. catat riwayat TAMBAH_ANTREAN
    4. kosongkan stack undo (titik final)
    """
    prioritas = prioritas_berikutnya()
    laporan = antrean_laporan[prioritas].dequeue()
    tiket = t.buat_dan_tambah_tiket(
        daftar_tiket, kode_tiket, laporan["nama_pelapor"],
        laporan["jenis_masalah"], laporan["deskripsi"], laporan["prioritas"])
    riwayat.catat_riwayat("TAMBAH_ANTREAN", kode_tiket, tiket["nama_pelapor"],
                          "-", t.ringkasan_tiket(tiket))
    undo.kosongkan_undo()
    return tiket
