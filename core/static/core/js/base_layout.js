document.addEventListener("DOMContentLoaded", () => {

    // Bootstrap tooltips
    document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
        new bootstrap.Tooltip(el);
    });

    const sidebar = document.getElementById("sidebar");
    const toggle = document.getElementById("sidebarToggle");

    if (!sidebar || !toggle) return;

    // State machine
    const STATES = ["expanded", "collapsed", "hidden"];

    let state = localStorage.getItem("sidebarState") || "expanded";

    // Direction:
    // 1 = Expanded -> Hidden
    // -1 = Hidden -> Expanded
    let direction = Number(localStorage.getItem("sidebarDirection")) || 1;

    applyState(state);

    toggle.addEventListener("click", () => {

        let index = STATES.indexOf(state);

        index += direction;

        if (index >= STATES.length) {
            index = STATES.length - 2; // collapsed
            direction = -1;
        }

        if (index < 0) {
            index = 1; // collapsed
            direction = 1;
        }

        state = STATES[index];

        localStorage.setItem("sidebarState", state);
        localStorage.setItem("sidebarDirection", direction);

        applyState(state);

    });

    function applyState(state) {

        sidebar.classList.remove("collapsed", "hidden");

        switch (state) {

            case "collapsed":
                sidebar.classList.add("collapsed");
                break;

            case "hidden":
                sidebar.classList.add("hidden");
                break;
        }
    }
});