# astronot-bandingin 🚀⚖️

> 📦 Bagian dari kumpulan [**astronot**](https://github.com/Afiq222/astronot): kumpulan skill Claude Code buat pejuang skripsi, TA, dan tesis.

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **bandingin 2–5 paper atau pendekatan berdampingan buat nulis tinjauan pustaka dan paragraf kebaruan yang jujur dan nggak kena semprot penguji.**

## Buat apa?

- Penguji nanya "apa bedanya penelitianmu dengan X?".
- Mau nulis bagian kebaruan tanpa klaim "pertama di dunia".
- Butuh tabel pembanding yang tiap selnya ada sumbernya.

## Cara kerjanya

1. **Tetapkan dimensi**: masalah, metode, data, ukuran, hasil, asumsi, batasan, akses, status terbit.
2. **Bikin kerangka tabel**: `buat_matriks.py` (sel awalnya "?").
3. **Isi dari bacaan**, tiap sel pakai halaman; yang cuma dari abstrak ditandai.
4. **Tandai "nggak bisa dibandingin langsung"** kalau data atau ukurannya beda.
5. **Tiga hal per pembanding**: yang ditambahkan, yang nggak dicakup, dikutip untuk apa.
6. **Tulis paragraf kebaruan** dengan pola aman dan uji: "paper apa yang bisa membantah ini?"

## Contoh ngobrol

- "Bandingin tiga paper ini dengan penelitianku."
- "Tulis paragraf kebaruan dari tabel pembanding ini."

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur dan aturan |
| `references/matriks_templat.md` | Dimensi pembanding dan contoh tabel |
| `references/menulis_kebaruan.md` | Pola paragraf kebaruan yang aman |
| `scripts/buat_matriks.py` | Bikin kerangka tabel pembanding |

## Pasang

```
git clone https://github.com/Afiq222/astronot-bandingin "$HOME/.claude/skills/astronot-bandingin"
```

Nggak butuh instalasi tambahan (cukup Python 3). Skrip bisa diuji dengan menjalankannya tanpa argumen (`python scripts/<nama>.py`).

## 🌍 Pakai di luar Claude Code

Format skill ini (`SKILL.md` + `references/` + `scripts/`) adalah format **Agent Skills**.

- **claude.ai / Claude Desktop:** unduh ZIP repo ini, lalu unggah lewat Settings → Capabilities → Skills (nama menu bisa beda tiap versi). ✅ Jalan penuh.
- **ChatGPT / Gemini:** bikin Custom GPT atau Gem, tempel isi `SKILL.md` (tanpa bagian `---` paling atas) ke instruksi, dan unggah `references/` sebagai berkas pengetahuan. Skrip tidak jalan otomatis.
- **Alat coding lain:** cek dokumentasinya soal dukungan format `SKILL.md`, lalu salin folder ini ke tempat yang ditentukan.

## Batasan

- Cuma membandingkan yang sudah dibaca; sel dari abstrak ditandai.
- Klaim "belum ada" selalu dibatasi pada penelusuran yang dilakukan.
- Contoh kalimat dari Claude itu bahan; tulis ulang pakai gayamu.

---

## 🚀 Seri astronot

Semua skill ada di satu tempat: [**github.com/Afiq222/astronot**](https://github.com/Afiq222/astronot).

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
