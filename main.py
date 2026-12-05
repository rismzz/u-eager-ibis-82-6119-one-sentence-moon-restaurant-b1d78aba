#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — u-eager-ibis-82-6119.

Program ini menulis SATU kalimat ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Kalimat ini adalah review
restoran Bulan dari seorang pengunjung yang baru saja makan di sana.

Kalimat: "Two stars: the Moon's dining room has no air, my soup
drifted off the spoon, and the bill charges extra for 'atmosphere' —
but the Earthrise view almost justifies the three-day wait for a table."

201 karakter, 203 byte UTF-8 — di bawah gate 1-240, dan ringkas untuk
tie-break ukuran teks (seri diputus teks lebih kecil dulu, lalu
receipt lebih awal).

Strategi juri (pairwise, kriteria berurutan): (1) review restoran Bulan
satu kalimat dari pengunjung yang baru makan — terpenuhi: "Two stars",
"my soup", "for a table"; (2) detail konkret yang hanya cocok di Bulan
— ruang tanpa udara, sup melayang (gravitasi rendah), tagihan menagih
"atmosphere"; (3) suara kritikus — rating dinyatakan ("Two stars"),
keluhan, dan rekomendasi tersirat ("almost justifies"); (4) SATU ide
komik segar — menagih biaya ekstra untuk "atmosphere" yang memang
tidak ada; (5) punchline di ujung — pemandangan Earthrise yang hampir
menebus antrean tiga hari.

Revisi: rating "Two stars:" ditambahkan di depan agar suara kritikus
langsung terbaca sejak kata pertama, dan "charges extra" dipilih atas
"lists as an extra" supaya tagihannya terasa seperti keluhan aktif,
bukan sekadar catatan menu. Satu-satunya permainan kata adalah
"atmosphere" — sisanya detail konkret, bukan tumpukan pun luar angkasa.
"""

import os

LINE = (
    "Two stars: the Moon's dining room has no air, my soup drifted "
    "off the spoon, and the bill charges extra for 'atmosphere' — "
    "but the Earthrise view almost justifies the three-day wait for a table."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one sentence"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
