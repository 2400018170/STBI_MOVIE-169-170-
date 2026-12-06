
import ijson
import csv

# Lokasi file
file_json = "dataset/CineSubBench.json"
file_csv = "dataset/movies.csv"

jumlah_data = 0
data_dilewati = 0

print("Mulai mengolah dataset CineSubBench...")

with open(file_json, "rb") as file_input:
    with open(file_csv, "w", newline="", encoding="utf-8-sig") as file_output:

        kolom = [
            "id",
            "title",
            "releaseYear",
            "genres",
            "synopsis"
        ]

        writer = csv.DictWriter(
            file_output,
            fieldnames=kolom
        )

        writer.writeheader()

        # Membaca JSON satu film demi satu film
        for film in ijson.items(file_input, "item"):

            title = film.get("title")
            synopsis = film.get("synopsis")

            # Melewati data yang tidak memiliki
            # judul atau sinopsis
            if not title or not synopsis:
                data_dilewati += 1
                continue

            genres = film.get("genres", [])

            # Mengubah genre menjadi teks
            if isinstance(genres, list):
                genres = ", ".join(map(str, genres))

            writer.writerow({
                "id": film.get("id", ""),
                "title": title,
                "releaseYear": film.get("releaseYear", ""),
                "genres": genres,
                "synopsis": synopsis
            })

            jumlah_data += 1

            if jumlah_data % 100 == 0:
                print(f"Data berhasil diproses: {jumlah_data}")

print("\nPENGOLAHAN DATASET SELESAI!")
print("Jumlah data berhasil:", jumlah_data)
print("Jumlah data dilewati:", data_dilewati)
print("File hasil:", file_csv)