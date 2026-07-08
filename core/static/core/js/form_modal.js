document.addEventListener("DOMContentLoaded", function () {

    const modalElement = document.getElementById("formModal");
    const modal = new bootstrap.Modal(modalElement);

    let activeButton = null;
    
    // Open modal and load form
    document.querySelectorAll("[data-url]").forEach(button => {

        button.addEventListener("click", function (e) {

            e.preventDefault();

            if (activeButton) return;

            activeButton = e.currentTarget;
            activeButton.disabled = true;

            document.getElementById("formModalLabel").textContent = this.dataset.name;

            document.getElementById("modal-body").innerHTML = `
                <div class="text-center p-5">
                    <div class="spinner-border" role="status">
                        <span class="visually-hidden">Loading...</span>
                    </div>
                </div>
            `;

            modal.show();

            fetch(this.dataset.url)
                .then(response => {
                    if (!response.ok) {
                        throw new Error(`HTTP ${response.status}`);
                    }
                    return response.text();
                })
                .then(html => {

                    document.getElementById("modal-body").innerHTML = html;

                    initializeSubmitButtons(document.getElementById("modal-body"));
                    
                    bindForm();


                })
                .catch(error => {
                    console.error(error);

                    document.getElementById("modal-body").innerHTML = `
                        <div class="text-center p-5">
                            <p class="text-danger">Failed to load the form.</p>
                        </div>
                    `;

                    if (activeButton) {
                        activeButton.disabled = false;
                        activeButton = null;
                    }
                });

        });

    });

    modalElement.addEventListener("hidden.bs.modal", function () {
        if (activeButton) {
            activeButton.disabled = false;
            activeButton = null;
        }
    });

    function bindForm() {

        const form = document.getElementById("itemForm");

        if (!form) {
            return;
        }

        form.addEventListener("submit", function (e) {

            e.preventDefault();

            fetch(form.action || window.location.href, {
                method: "POST",
                body: new FormData(form),
                headers: {
                    "X-Requested-With": "XMLHttpRequest"
                }
            })
            .then(response => response.json())
            .then(data => {

                if (data.success) {

                    modal.hide();

                    // Simplest approach
                    location.reload();

                } else {

                    document.getElementById("modal-body").innerHTML = data.html;

                    // Rebind because the form HTML was replaced
                    bindForm();

                }

            })
            .catch(error => console.error(error));

        });

    }

    // Restrict phone field to only acccept numbers
    document.addEventListener("input", function (e) {
        if (e.target.name === "phone") {
            e.target.value = e.target.value.replace(/\D/g, "");
        }
    });

});