#!/usr/bin/env python3
"""Cerita pendek untuk animasi AI — "Payung Merah".

Satu cerita pendek orisinal berbahasa Indonesia (di bawah 1000 karakter)
yang ditulis ke /output/entry.txt. Standar library saja, deterministik,
tanpa jaringan.
"""

import os

STORY = (
    "Di ujung pasar malam, di bawah lampu gantung, Pak Wiryo menambal "
    "payung. Jarumnya naik turun menembus kain merah yang sobek, "
    "sementara hujan menetes dari terpal dan aspal panas menguap. Seorang "
    "anak tujuh tahun berdiri di depannya, sandal berlumpur, memeluk "
    "payung patah itu seperti boneka. \"Bisa, Pak?\" tanyanya. "
    "\"Bisa,\" kata Wiryo. \"Tunggu di bangku itu.\" Ia membuka lapisan "
    "dalam payung. Di sana, dijahit dengan benang biru yang sudah pudar, "
    "ada sebuah nama: RATNA. Tangan Wiryo berhenti. Jarumnya jatuh. "
    "Ratna — anak perempuannya, yang merantau dua puluh tahun lalu dan "
    "tak pernah kembali. Di luar, anak itu menendang-nendang kerikil. "
    "Ia menyelesaikan jahitan terakhir, mengangkat payung itu, dan "
    "membukanya — kain merah mekar di bawah lampu seperti bunga. "
    "\"Nak,\" panggilnya, suaranya gemetar, \"siapa nama ibumu?\" Anak "
    "itu tersenyum. \"Ibu Ratna. Ibu bilang, payung ini dulu punya "
    "nenek.\" Wiryo tertawa — tawa pertama dalam dua puluh tahun yang "
    "tidak terdengar sendirian."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote /output/entry.txt ({len(STORY)} characters)")


if __name__ == "__main__":
    main()
