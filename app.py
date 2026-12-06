
from flask import Flask, render_template, request
from retrieval import cari_film
from tmdb import cari_poster

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    hasil = []
    query = ""

    if request.method == "POST":

        query = request.form.get("query", "").strip()

        if query:
            hasil = cari_film(query)

            # Mengambil poster setiap film dari TMDB
            for film in hasil:
                film["poster"] = cari_poster(film["title"])

    return render_template(
        "index.html",
        hasil=hasil,
        query=query,
        jumlah_hasil=len(hasil)
    )


if __name__ == "__main__":
    app.run(debug=True)
