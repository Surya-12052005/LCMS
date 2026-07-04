const searchToggle = document.getElementById("searchToggle");
const searchBar = document.getElementById("searchBar");

searchToggle.addEventListener("click", () => {
    const isHidden = searchBar.classList.toggle("d-none");

    searchToggle.classList.toggle("btn-primary", !isHidden);
    searchToggle.classList.toggle("btn-outline-primary", isHidden);
});