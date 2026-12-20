"""
antrean.py
Tahap 4: Sistem Antrean Laporan menggunakan Queue (FIFO).

Fitur:
1. Menambahkan laporan masalah ke antrean.
2. Mengelola antrean berdasarkan prioritas.
3. Melihat laporan berikutnya.
4. Mengeluarkan laporan dari antrean.
5. Mengubah laporan menjadi tiket.
"""

import tiket as t
import riwayat
import undoh 


# =====================================================
# CLASS QUEUE
# =====================================================

class Queue:
    """Implementasi Queue menggunakan list Python."""

    def __init__(self):
        self._data = []

    def enqueue(self, item):
        """Menambahkan data ke belakang antrean."""
        self._data.append(item)

    def dequeue(self):
        """Mengambil data paling depan."""
        if self.is_empty():
            return None
        return self._data.pop(0)

    def front(self):
        """Melihat data paling depan tanpa menghapusnya."""
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):
        """Mengembalikan salinan isi antrean."""
        return self._data.copy()


# =====================================================
# ANTREAN BERDASARKAN PRIORITAS
# =====================================================

URUTAN_PRIORITAS = ["Tinggi", "Sedang", "Rendah"]

antrean_laporan = {
    "Tinggi": Queue(),
    "Sedang": Queue(),
    "Rendah": Queue()
}

nomor_laporan = 0


# =====================================================
# MENAMBAHKAN LAPORAN MASALAH
# =====================================================

def laporkan_masalah(nama, jenis, deskripsi, prioritas):
    """
    Menambahkan laporan baru ke antrean.

    Mengembalikan:
        laporan, posisi
    """

    global nomor_laporan

    if prioritas not in antrean_laporan:
        raise ValueError("Prioritas laporan tidak valid.")

    nomor_laporan += 1

    laporan = {
        "no_laporan": nomor_laporan,
        "nama_pelapor": nama,
        "jenis_masalah": jenis,
        "deskripsi": deskripsi,
        "prioritas": prioritas
    }

    antrean_laporan[prioritas].enqueue(laporan)

    posisi = antrean_laporan[prioritas].size()

    return laporan, posisi


# =====================================================
# MENENTUKAN PRIORITAS BERIKUTNYA
# =====================================================

def prioritas_berikutnya():
    """
    Mengembalikan prioritas tertinggi
    yang masih memiliki laporan.
    """

    for prioritas in URUTAN_PRIORITAS:
        if not antrean_laporan[prioritas].is_empty():
            return prioritas

    return None


# =====================================================
# MELIHAT LAPORAN BERIKUTNYA
# =====================================================

def lihat_laporan_berikutnya():
    """Melihat laporan terdepan tanpa menghapusnya."""

    prioritas = prioritas_berikutnya()

    if prioritas is None:
        return None

    return antrean_laporan[prioritas].front()


# =====================================================
# MENGELUARKAN LAPORAN BERIKUTNYA
# =====================================================

def keluarkan_laporan_berikutnya():
    """Mengeluarkan laporan terdepan dari antrean."""

    prioritas = prioritas_berikutnya()

    if prioritas is None:
        return None

    return antrean_laporan[prioritas].dequeue()


# =====================================================
# MENCATAT LAPORAN MENJADI TIKET
# =====================================================

def catat_laporan_menjadi_tiket(daftar_tiket, kode):
    """
    Mengubah laporan berikutnya menjadi tiket.

    Laporan dikeluarkan setelah tiket berhasil dibuat.
    """

    laporan = lihat_laporan_berikutnya()

    if laporan is None:
        return None

    # Membuat tiket menggunakan fungsi inti tiket.py
    tiket_baru = t.buat_dan_tambah_tiket(
        daftar_tiket,
        kode,
        laporan["nama_pelapor"],
        laporan["jenis_masalah"],
        laporan["deskripsi"],
        laporan["prioritas"]
    )

    # Mengeluarkan laporan setelah tiket berhasil dibuat
    keluarkan_laporan_berikutnya()

    # Mencatat riwayat penambahan tiket
    riwayat.catat_riwayat(
        "TAMBAH",
        kode,
        laporan["nama_pelapor"],
        "-",
        t.ringkasan_tiket(tiket_baru)
    )

    # Pencatatan laporan menjadi tiket adalah titik final
    undoh.kosongkan_undo()

    return tiket_baru