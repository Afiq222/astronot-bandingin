---
name: astronot-bandingin
description: Bandingin 2–5 paper atau pendekatan secara berdampingan (masalah, metode, data, ukuran, hasil, asumsi, batasan) buat nulis tinjauan pustaka dan bagian kebaruan. Pakai kalau pengguna bilang "bandingin paper-paper ini", "bikin tabel pembanding", "apa bedanya penelitianku dengan X", "kebaruanku apa", "pembanding terdekat", atau mau nulis paragraf kebaruan yang nggak kena semprot penguji.
---

# astronot-bandingin 🚀⚖️

Penguji paling sering nanya: "Apa bedanya penelitianmu dengan penelitian X?" Skill ini bantu bikin **tabel pembanding** dan **paragraf kebaruan** yang jujur: nunjukin apa yang masing-masing paper tambahkan, mana yang nggak bisa dibandingin langsung, dan paper mana dikutip untuk apa. Tanpa klaim "pertama di dunia".

## Yang dibutuhkan

- Catatan baca tiap paper (bisa dibuat pakai `astronot-bacapaper`) atau PDF-nya. Kalau cuma abstrak yang dibaca, tulis begitu di tabel; jangan pura-pura sudah baca penuh.
- Ringkasan penelitianmu sendiri (masalah, metode, evaluasi) sebagai kolom pembanding.

## Alurnya

1. **Tetapkan dimensi pembanding** sesuai topikmu. Bawaan di `references/matriks_templat.md`: masalah, pendekatan/metode, data/objek uji, ukuran evaluasi, hasil utama, asumsi, batasan, akses (terbuka/tertutup), status terbit.
2. **Bikin kerangka tabel**: `python scripts/buat_matriks.py "Paper A" "Paper B" "Penelitianku" --dimensi masalah metode data ukuran hasil batasan` nulis tabel Markdown kosong.
3. **Isi sel dari bacaan**, tiap sel diberi halaman `(hlm. N)`. Sel yang belum jelas ditulis `? (belum dicek)`, bukan ditebak.
4. **Tandai "nggak bisa dibandingin langsung"**: kalau datanya beda, ukurannya beda, atau domainnya beda, bilang di tabel. Membandingkan angka dari percobaan yang berbeda itu menyesatkan.
5. **Tulis tiga hal** per paper pembanding:
   - *yang ditambahkan* paper itu,
   - *yang tidak dicakup* (relatif terhadap penelitianmu),
   - *dikutip untuk apa* (klaim di naskahmu).
6. **Tulis paragraf kebaruan** pakai `references/menulis_kebaruan.md`: pembanding terdekat disebut dengan namanya, bedanya spesifik, dan klaim "belum ada" dibatasi pada apa yang benar-benar dicari (tanggal, basis data, string).
7. **Uji klaim kebaruan**: untuk tiap klaim, tanya "paper mana yang bisa membantahnya?" Kalau ada kemungkinan, lunakkan atau tambah pembatas.

## Aturan main

- **Hanya yang dibaca.** Sel yang diisi dari abstrak doang ditandai "(abstrak)".
- **Bedakan pembanding terdekat dan pelengkap.** Pembanding terdekat wajib dibedakan secara eksplisit; pelengkap cukup disebut.
- **Jangan menjelekkan paper lain.** Fokus pada perbedaan cakupan, bukan kelemahan.
- **Klaim "belum ada penelitian…"** selalu disertai batas pencarian. Lebih aman: "Penelitian ini berbeda dari X karena …".
- Rumusan dari Claude itu bahan; tulis ulang pakai gayamu dan baca sendiri pembanding terdekatnya sebelum menyatakan bedanya.

## Isi skill

- `references/matriks_templat.md`: dimensi pembanding dan contoh tabel.
- `references/menulis_kebaruan.md`: pola paragraf kebaruan yang aman, contoh bagus dan buruk.
- `scripts/buat_matriks.py`: bikin kerangka tabel pembanding Markdown (Python 3 saja).
