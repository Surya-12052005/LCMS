const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))

document.addEventListener("DOMContentLoaded", function () {
    const sidebarToggle = document.getElementById("sidebarToggle");
    const sidebar = document.getElementById("sidebar");

    if (sidebarToggle && sidebar) {
        const toggleIcon = sidebarToggle.querySelector("i");

        if (sidebar.classList.contains("collapsed")) {
            toggleIcon.classList.remove("bi-arrow-bar-left");
            toggleIcon.classList.add("bi-arrow-bar-right");
        }

        sidebarToggle.addEventListener("click", function () {
            sidebar.classList.toggle("collapsed");

            if (sidebar.classList.contains("collapsed")) {
                toggleIcon.classList.remove("bi-arrow-bar-left");
                toggleIcon.classList.add("bi-arrow-bar-right");
                localStorage.setItem("sidebarStatus", "collapsed");
            } else {
                toggleIcon.classList.remove("bi-arrow-bar-right");
                toggleIcon.classList.add("bi-arrow-bar-left");
                localStorage.setItem("sidebarStatus", "expanded");
            }
        });
    }
});