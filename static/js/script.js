
function bukaDetail(kartu) {
    const judul = kartu.dataset.title;
    const tahun = kartu.dataset.year;
    const genre = kartu.dataset.genres;
    const sinopsis = kartu.dataset.synopsis;
    const similarity = kartu.dataset.similarity;
    const poster = kartu.dataset.poster;

    document.getElementById("modalTitle").textContent = judul;
    document.getElementById("modalYear").textContent = tahun;
    document.getElementById("modalGenres").textContent = genre;
    document.getElementById("modalSimilarity").textContent = similarity;
    document.getElementById("modalSynopsis").textContent =
        sinopsis || "Sinopsis tidak tersedia.";

    const gambar = document.getElementById("modalPoster");

    if (poster) {
        gambar.src = poster;
        gambar.style.display = "block";
    } else {
        gambar.style.display = "none";
    }

    document.getElementById("movieModal").style.display = "flex";
}


function tutupDetail(event) {
    const modal = document.getElementById("movieModal");

    // Tutup jika tombol close diklik atau area luar modal diklik
    if (
        !event ||
        event.target === modal ||
        event.target.classList.contains("close-modal")
    ) {
        modal.style.display = "none";
    }
}
