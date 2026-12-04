"""Lentera di Ujung Sungai — make.fun entry.

A short story in Bahasa Indonesia (under 1000 characters) about an old
man, a paper boat and a tiny lantern, written to be visualised as an
AI animation.
"""

import os

ENTRY = "Setiap sore, Kakek Rian duduk di tepi sungai sambil melipat perahu kertas. Tangannya gemetar, tetapi lipatannya selalu rapi. Di dalam perahu kecil itu ia menyisipkan selembar doa yang ditulis tangan dan sebuah lentera mungil dari kulit jeruk. \"Untuk siapa, Kek?\" tanya Nara, cucunya yang baru tujuh tahun. Kakek tersenyum. \"Untuk sungai, supaya ia ingat jalan pulang.\" Malam itu, mereka melepaskan perahu ke air. Lentera itu menyala, bergoyang pelan di atas air, dan sungai membawanya menjauh, melewati jendela-jendela yang gelap. Nara melambaikan tangan sampai cahaya itu menjadi setitik kunang-kunang di kejauhan. \"Ia tidak hilang, kan, Kek?\" Kakek mengangguk pelan. \"Cahaya yang dilepas dengan cinta tidak pernah hilang. Ia hanya pindah tempat, menunggu di tikungan sungai, untuk seseorang yang juga sedang mencari jalan pulang."


def main():
    # The competition's gate reads /output/entry.txt; print the same story
    # to stdout so the entry is visible either way.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
