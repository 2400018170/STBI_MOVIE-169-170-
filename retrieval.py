
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocessing import preprocessing
from tmdb import cari_poster

# 1. Membaca dataset hasil preprocessing
df = pd.read_csv(
    "dataset/movies_preprocessed.csv",
    encoding="utf-8-sig"
)

print("JUMLAH DATA FILM:", len(df))

# 2. Mengolah judul dan sinopsis
judul = df["title"].fillna("").astype(str).apply(
    lambda x: " ".join(preprocessing(x))
)

sinopsis = df["sinopsis_bersih"].fillna("").astype(str)

# 3. Membuat model TF-IDF
vectorizer_judul = TfidfVectorizer()
vectorizer_sinopsis = TfidfVectorizer()

tfidf_judul = vectorizer_judul.fit_transform(judul)
tfidf_sinopsis = vectorizer_sinopsis.fit_transform(sinopsis)


# 4. Fungsi pencarian film
def cari_film(query, jumlah=10):

    # Preprocessing kata kunci
    query_bersih = " ".join(preprocessing(query))

    if not query_bersih:
        return []

    # Mengubah query menjadi vektor TF-IDF
    query_judul = vectorizer_judul.transform([query_bersih])
    query_sinopsis = vectorizer_sinopsis.transform([query_bersih])

    # Menghitung Cosine Similarity
    skor_judul = cosine_similarity(
        query_judul, tfidf_judul
    ).flatten()

    skor_sinopsis = cosine_similarity(
        query_sinopsis, tfidf_sinopsis
    ).flatten()

    # Menggabungkan skor dengan bobot
    skor = (0.6 * skor_judul) + (0.4 * skor_sinopsis)

    # Mengurutkan hasil berdasarkan skor tertinggi
    hasil_index = skor.argsort()[::-1]

    hasil = []

    for index in hasil_index:

        if skor[index] > 0:

            hasil.append({
                "id": int(df.iloc[index]["id"]),
                "title": df.iloc[index]["title"],
                "year": int(df.iloc[index]["releaseYear"]),
                "genres": df.iloc[index]["genres"],
                "synopsis": df.iloc[index]["synopsis"],
                "similarity": round(float(skor[index]), 4),
                "percentage": round(float(skor[index]) * 100, 2),
                "poster": cari_poster(str(df.iloc[index]["title"]))
            })

        if len(hasil) == jumlah:
            break

    return hasil


# 5. Pengujian melalui terminal
if __name__ == "__main__":

    query = input("Masukkan kata kunci film: ")

    hasil = cari_film(query)

    print("\nHASIL PENCARIAN FILM")
    print("Kata kunci:", query)

    if hasil:
        for film in hasil:
            print("\nJudul:", film["title"])
            print("Tahun:", film["year"])
            print("Genre:", film["genres"])
            print("Similarity:", film["similarity"])
            print("Persentase:", str(film["percentage"]) + "%")
            print("Poster:", film["poster"])
    else:
        print("Tidak ditemukan film yang relevan.")
