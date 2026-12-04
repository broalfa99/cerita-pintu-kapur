#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI -- 'Pintu Kapur'.

Writes one original short story (Bahasa Indonesia, at most 1000
characters) to /output/entry.txt.
"""

import os

STORY = (
    "Setiap pagi sebelum ayam berkokok, Kakek Samin menggambar sebuah pintu "
    "di tembok gang dengan kapur warna-warni: pintu merah, gagang kuning, "
    "jendela kecil, dan angka tujuh di atasnya. Debu kapur menempel di "
    "jari-jarinya yang keriput. Cucunya, Nara, selalu bertanya kenapa. "
    "\"Supaya kalau kau rindu rumah, kau tahu jalan pulang,\" jawab kakek "
    "sambil tersenyum. Lalu Nara pindah ke kota bersama ibunya, koper kecil "
    "di tangan dan sepatu merah di kaki. Gang itu jadi sepi; hanya suara "
    "kapur yang berderit di tembok. Tapi kakek tetap menggambar, setiap "
    "pagi, meski hujan malam menghapusnya dan pagi ia menggambar lagi. "
    "Bertahun-tahun kemudian, Nara pulang — koper kecil yang sama, sepatu "
    "merah yang sudah lusuh. Di ujung gang, tembok itu penuh pintu-pintu "
    "kapur yang pudar. Ia berlutut, mengambil kapur biru, dan menggambar "
    "sebuah pintu kecil di samping pintu kakek. \"Sekarang giliran Kakek,\" "
    "bisiknya. \"Supaya Kakek juga tahu jalan pulang.\" Kakek tertawa, dan "
    "gang itu tidak sepi lagi."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of range"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
