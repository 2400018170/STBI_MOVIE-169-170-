
import re
import pandas as pd
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

# Inisialisasi stemmer
stemmer = PorterStemmer()

# Stopwords bahasa Inggris
stopwords = set(ENGLISH_STOP_WORDS)


def preprocessing(teks):
    if not isinstance(teks, str):
        return []

    # 1. Case Folding
    teks = teks.lower()

    # 2. Cleaning
    teks = re.sub(r'[^a-z\s]', ' ', teks)

    # 3. Tokenization
    token = teks.split()

    # 4. Stopword Removal
    token = [
        kata for kata in token
        if kata not in stopwords
    ]

    # 5. Stemming
    token = [
        stemmer.stem(kata)
        for kata in token
    ]

    return token


# Membaca dataset film
# df = pd.read_csv(
#     "dataset/movies.csv",
#     encoding="utf-8-sig"
# )

# Preprocessing seluruh sinopsis
# df["hasil_preprocessing"] = df["synopsis"].apply(preprocessing)

# Menggabungkan hasil token
# df["sinopsis_bersih"] = df["hasil_preprocessing"].apply(
#     lambda kata: " ".join(kata)
# )

# Menampilkan hasil
# print("JUMLAH DATA FILM:", len(df))

# print("\nCONTOH HASIL PREPROCESSING:")

# for i in range(min(5, len(df))):
#     print("\nJudul:", df.loc[i, "title"])
#     print("Sinopsis asli:", df.loc[i, "synopsis"][:200])
#     print("Hasil preprocessing:", df.loc[i, "sinopsis_bersih"][:200])

# Menyimpan hasil preprocessing
# df.to_csv(
#     "dataset/movies_preprocessed.csv",
#     index=False,
#     encoding="utf-8-sig"
# )

# print("\nPREPROCESSING SELURUH DATASET BERHASIL!")
