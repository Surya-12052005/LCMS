document.addEventListener("DOMContentLoaded", function () {

    // Bootstrap tooltips
    document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
        new bootstrap.Tooltip(el);
    });

    const sidebar = document.getElementById("sidebar");
    const toggle = document.getElementById("sidebarToggle");

    if (!sidebar || !toggle) return;

    const icon = toggle.querySelector("i");

    // -------------------------
    // Restore saved state
    // -------------------------

    const state = localStorage.getItem("sidebarStatus") || "expanded";

    sidebar.classList.remove("collapsed", "hidden");

    switch (state) {
        case "collapsed":
            sidebar.classList.add("collapsed");
            break;

        case "hidden":
            sidebar.classList.add("hidden");
            break;
    }

    updateIcon();

    // -------------------------
    // Toggle click
    // -------------------------

    toggle.addEventListener("click", function () {

        if (!sidebar.classList.contains("collapsed") &&
            !sidebar.classList.contains("hidden")) {

            // Expanded -> Collapsed
            sidebar.classList.add("collapsed");
            localStorage.setItem("sidebarStatus", "collapsed");

        }
        else if (sidebar.classList.contains("collapsed")) {

            // Determine where we came from
            const previous = localStorage.getItem("sidebarPrevious") || "expanded";

            if (previous === "hidden") {
                // Collapsed -> Expanded
                sidebar.classList.remove("collapsed");
                localStorage.setItem("sidebarStatus", "expanded");
                localStorage.setItem("sidebarPrevious", "expanded");
            } else {
                // Collapsed -> Hidden
                sidebar.classList.remove("collapsed");
                sidebar.classList.add("hidden");
                localStorage.setItem("sidebarStatus", "hidden");
                localStorage.setItem("sidebarPrevious", "hidden");
            }

        }
        else {

            // Hidden -> Collapsed
            sidebar.classList.remove("hidden");
            sidebar.classList.add("collapsed");
            localStorage.setItem("sidebarStatus", "collapsed");
            localStorage.setItem("sidebarPrevious", "hidden");

        }

        updateIcon();

    });

    // -------------------------
    // Update button icon
    // -------------------------

    function updateIcon() {

        icon.className = "fs-5 bi";

        if (sidebar.classList.contains("hidden")) {

            // Sidebar hidden
            icon.classList.add("bi-arrow-right-circle");

        }
        else if (sidebar.classList.contains("collapsed")) {

            // Icons only
            icon.classList.add("bi-layout-sidebar-inset");

        }
        else {

            // Fully expanded
            icon.classList.add("bi-layout-sidebar");

        }

    }

});