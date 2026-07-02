function updateClock() {
    const now = new Date();

    document.getElementById("date").innerHTML =
        now.toLocaleDateString();

    document.getElementById("clock").innerHTML =
        now.toLocaleTimeString().toUpperCase();
}

updateClock();
setInterval(updateClock, 1000);