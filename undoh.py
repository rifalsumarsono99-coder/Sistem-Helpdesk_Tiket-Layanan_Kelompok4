"""
undo.py
Tahap 3: Fitur Undo dengan Stack (LIFO) buatan sendiri.

Stack undo hanya menyimpan aksi yang MASIH bisa dibatalkan, dan menyusut
saat dipakai. Ini berbeda dengan riwayat yang permanen dan terus bertambah.

Modul lain hanya boleh memakai operasi Stack (push, pop, peek, is_empty, size),
tidak boleh membaca isi _data secara langsung.
"""

import tiket as t
import riwayat


class Stack:
    """Stack berbasis list Python (elemen terakhir = top)."""

    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        """Ambil elemen top. Mengembalikan None jika kosong (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self):
        """Lihat elemen top tanpa mengeluarkannya. None jika kosong."""
        if self.is_empty():
            return None
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def kosongkan(self):
        """Kosongkan stack memakai pop() berulang sampai is_empty()."""
        while not self.is_empty():
            self.pop()


# Satu-satunya stack undo untuk seluruh program
daftar_undo = Stack()


def rekam_undo(aksi, kode_tiket, data_pulih, posisi=None):
    """SATU fungsi perekaman, dipanggil dari F1, F4, dan F6 setelah aksi berhasil.

    data_pulih:
      TAMBAH      -> "-"
      UBAH_STATUS -> status lama (str)
      HAPUS       -> salinan dict tiket (tiket.copy())
    posisi: hanya untuk HAPUS (indeks tiket sebelum dihapus).
    """
    entri = {"aksi": aksi, "kode_tiket": kode_tiket, "data_pulih": data_pulih}
    if posisi is not None:
        entri["posisi"] = posisi
    daftar_undo.push(entri)


def kosongkan_undo():
    """Dipakai Q3 Antrean: pencatatan laporan menjadi tiket adalah titik final."""
    daftar_undo.kosongkan()


def jumlah_aksi_undo():
    return daftar_undo.size()


def deskripsi_aksi_teratas():
    """Teks aksi yang akan dibatalkan berikutnya (pakai peek, stack tidak berubah).
    Mengembalikan None jika stack kosong."""
    if daftar_undo.is_empty():
        return None
    entri = daftar_undo.peek()
    kode = entri["kode_tiket"]
    if entri["aksi"] == "UBAH_STATUS":
        return f"UBAH_STATUS tiket {kode} (status lama: {entri['data_pulih']})"
    if entri["aksi"] == "HAPUS":
        return f"HAPUS tiket {kode} (posisi semula: {entri['posisi'] + 1})"
    return f"TAMBAH tiket {kode}"


# ---------------------------------------------------------------------------
# Pembatalan per jenis aksi. Semua memakai fungsi INTI dari tiket.py
# (bukan F1/F4/F6) agar tidak merekam undo / riwayat biasa lagi.
# ---------------------------------------------------------------------------

def _batalkan_tambah(daftar_tiket, entri):
    tiket = t.cari_tiket_by_kode(daftar_tiket, entri["kode_tiket"])
    nama = tiket["nama_pelapor"]
    ringkasan = t.ringkasan_tiket(tiket)
    t.hapus_tiket(daftar_tiket, tiket)
    riwayat.catat_riwayat("UNDO", entri["kode_tiket"], nama, ringkasan, "-",
                          aksi_dibatalkan="TAMBAH")
    return f"Undo berhasil: pencatatan tiket {entri['kode_tiket']} dari {nama} dibatalkan."


def _batalkan_ubah_status(daftar_tiket, entri):
    tiket = t.cari_tiket_by_kode(daftar_tiket, entri["kode_tiket"])
    status_sekarang = tiket["status"]
    status_lama = entri["data_pulih"]
    t.ubah_status_ke(tiket, status_lama)
    riwayat.catat_riwayat("UNDO", entri["kode_tiket"], tiket["nama_pelapor"],
                          status_sekarang, status_lama, aksi_dibatalkan="UBAH_STATUS")
    return (f"Undo berhasil: status tiket {entri['kode_tiket']} dikembalikan "
            f"dari {status_sekarang} menjadi {status_lama}.")


def _batalkan_hapus(daftar_tiket, entri):
    tiket = entri["data_pulih"].copy()
    t.sisipkan_tiket(daftar_tiket, entri["posisi"], tiket)
    riwayat.catat_riwayat("UNDO", entri["kode_tiket"], tiket["nama_pelapor"], "-",
                          t.ringkasan_tiket(tiket), aksi_dibatalkan="HAPUS")
    return (f"Undo berhasil: tiket {entri['kode_tiket']} dari "
            f"{tiket['nama_pelapor']} dikembalikan ke sistem.")


PEMBATAL_AKSI = {
    "TAMBAH": _batalkan_tambah,
    "UBAH_STATUS": _batalkan_ubah_status,
    "HAPUS": _batalkan_hapus,
}


def undo_terakhir(daftar_tiket):
    """Membatalkan SATU aksi teratas. Mengembalikan (berhasil, pesan).
    Undo tidak merekam entri baru ke stack."""
    if daftar_undo.is_empty():
        return False, "Tidak ada aksi yang bisa dibatalkan."
    entri = daftar_undo.pop()
    pesan = PEMBATAL_AKSI[entri["aksi"]](daftar_tiket, entri)
    return True, pesan
