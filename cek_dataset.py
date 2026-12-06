
import json

file_path = "dataset/CineSubBench.json"

# Membaca satu objek film pertama tanpa memuat
# seluruh dataset 1,47 GB ke memori
decoder = json.JSONDecoder()

with open(file_path, "r", encoding="utf-8") as file:
    buffer = ""
    film = None

    while film is None:
        chunk = file.read(100000)

        if not chunk:
            break

        buffer += chunk

        posisi = buffer.find("{")

        if posisi != -1:
            try:
                film, _ = decoder.raw_decode(buffer, posisi)
            except json.JSONDecodeError:
                continue

if film is None:
    print("Data film tidak berhasil dibaca.")
else:
    print("ATRIBUT DATASET:")
    for kolom in film.keys():
        print("-", kolom)

    print("\nCONTOH ISI DATA:")
    for kolom, isi in film.items():
        print(f"\n{kolom}:")
        print(str(isi)[:500])

print("\nCONTOH SINOPSIS FILM:")
print(film.get("synopsis"))

print("\nCONTOH PLOT FILM:")
print(film.get("plot"))

print("\nCONTOH STORYLINE FILM:")
print(film.get("storyline"))
