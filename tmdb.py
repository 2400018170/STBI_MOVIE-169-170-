
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TMDB_API_TOKEN = os.getenv("TMDB_API_TOKEN")

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"


def cari_poster(judul):
    if not TMDB_API_TOKEN:
        print("TMDB API Token tidak ditemukan.")
        return None

    url = f"{BASE_URL}/search/movie"

    headers = {
        "Authorization": f"Bearer {TMDB_API_TOKEN}",
        "accept": "application/json"
    }

    params = {
        "query": judul,
        "language": "en-US"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        hasil = data.get("results", [])

        if hasil and hasil[0].get("poster_path"):
            return IMAGE_URL + hasil[0]["poster_path"]

        return None

    except requests.RequestException as error:
        print("Gagal mengambil poster:", error)
        return None
