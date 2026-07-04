const searchToggle = document.getElementById("searchToggle");
const searchBar = document.getElementById("searchBar");

searchToggle.addEventListener("click", () => {
    const isHidden = searchBar.classList.toggle("d-none");

    // Active when search bar is visible
    searchToggle.classList.toggle("active", !isHidden);
});