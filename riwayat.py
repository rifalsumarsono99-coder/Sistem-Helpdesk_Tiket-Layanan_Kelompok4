"""
riwayat.py
Tahap 2: Riwayat penanganan tiket dengan Doubly Linked List buatan sendiri.

Rantai riwayat HARUS linked list (tidak boleh list/deque/dict bawaan).
Satu node menyimpan satu dict catatan riwayat.

Catatan riwayat hanya bertambah (append-only): tidak pernah diubah/dihapus.
"""

from datetime import datetime

AKSI_RIWAYAT = ("TAMBAH", "UBAH_STATUS", "HAPUS", "UNDO", "TAMBAH_ANTREAN")


class Node:
    """Satu simpul: menyimpan data dan pointer ke node sebelum/sesudahnya."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly Linked List dengan pointer head dan tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._ukuran = 0

    def insert_akhir(self, data):
        """Tambah node di akhir. O(1) karena ada pointer tail."""
        node_baru = Node(data)
        if self.tail is None:          # list masih kosong
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self._ukuran += 1

    def ukuran(self):
        return self._ukuran

    def is_empty(self):
        return self.head is None

    def iter_maju(self):
        """Traversal dari head (terlama) ke tail (terbaru) lewat pointer next."""
        sekarang = self.head
        while sekarang is not None:
            yield sekarang.data
            sekarang = sekarang.next

    def iter_mundur(self, batas=None):
        """Traversal dari tail (terbaru) mundur lewat pointer prev.
        Jika 'batas' diisi, berhenti setelah sebanyak itu catatan."""
        sekarang = self.tail
        terambil = 0
        while sekarang is not None and (batas is None or terambil < batas):
            yield sekarang.data
            sekarang = sekarang.prev
            terambil += 1


# Satu-satunya objek riwayat untuk seluruh program
daftar_riwayat = DoublyLinkedList()


def catat_riwayat(aksi, kode_tiket, nama_pelapor, nilai_lama, nilai_baru,
                  aksi_dibatalkan="-"):
    """SATU fungsi pencatatan, dipanggil dari semua fitur yang mengubah data."""
    catatan = {
        "no_urut": daftar_riwayat.ukuran() + 1,   # naik otomatis, tidak pernah duplikat
        "aksi": aksi,
        "kode_tiket": kode_tiket,
        "nama_pelapor": nama_pelapor,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,
    }
    daftar_riwayat.insert_akhir(catatan)
    return catatan


def hitung_ringkasan_aksi():
    """Jumlah catatan per jenis aksi (dihitung lewat traversal)."""
    ringkasan = {aksi: 0 for aksi in AKSI_RIWAYAT}
    for catatan in daftar_riwayat.iter_maju():
        ringkasan[catatan["aksi"]] += 1
    ringkasan["total"] = daftar_riwayat.ukuran()
    return ringkasan


def iter_riwayat_tiket(kode_tiket):
    """Catatan milik satu kode tiket (exact match), urut terlama ke terbaru.
    Tetap bekerja untuk tiket yang sudah dihapus dari daftar tiket."""
    for catatan in daftar_riwayat.iter_maju():
        if catatan["kode_tiket"] == kode_tiket:
            yield catatan


def hitung_riwayat_tiket(kode_tiket):
    jumlah = 0
    for _ in iter_riwayat_tiket(kode_tiket):
        jumlah += 1
    return jumlah


def validasi_jumlah(teks):
    """Validasi N untuk R4: harus bilangan bulat > 0."""
    try:
        jumlah = int(teks.strip())
    except ValueError:
        return None, "Jumlah harus berupa angka bulat lebih dari 0."
    if jumlah <= 0:
        return None, "Jumlah harus berupa angka bulat lebih dari 0."
    return jumlah, None
