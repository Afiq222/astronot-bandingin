"""Bikin kerangka tabel pembanding (Markdown): satu kolom per paper, satu baris per dimensi.

Pakai:
  python buat_matriks.py "Paper A" "Paper B" "Penelitianku" --dimensi masalah metode data ukuran hasil batasan
Tanpa --dimensi dipakai dimensi bawaan. Sel diisi '?' supaya kelihatan mana yang belum dicek.
Baris 'Dibandingkan langsung?' selalu ditambahkan: angka dari percobaan berbeda menyesatkan.
"""
import argparse, sys

BAWAAN = ['masalah', 'metode', 'data/objek uji', 'ukuran evaluasi', 'hasil utama', 'asumsi',
          'batasan', 'akses', 'status terbit']


def matriks(papers, dimensi):
    kepala = '| Dimensi | ' + ' | '.join(papers) + ' |'
    garis = '|---|' + '---|' * len(papers)
    baris = [f'| {d.capitalize()} | ' + ' | '.join('?' for _ in papers) + ' |' for d in dimensi]
    baris.append('| Dibandingkan langsung? | ' + ' | '.join('?' for _ in papers) + ' |')
    return '\n'.join([kepala, garis] + baris)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('papers', nargs='+')
    ap.add_argument('--dimensi', nargs='*')
    a = ap.parse_args()
    print(matriks(a.papers, a.dimensi or BAWAAN))


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        t = matriks(['A', 'B'], ['masalah', 'metode'])
        baris = t.split('\n')
        assert baris[0] == '| Dimensi | A | B |'
        assert baris[1] == '|---|---|---|'
        assert baris[2] == '| Masalah | ? | ? |'
        assert 'Dibandingkan langsung?' in baris[-1] and len(baris) == 5
        print('uji diri ok')
    else:
        main()
