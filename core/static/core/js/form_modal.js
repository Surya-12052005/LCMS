document.addEventListener("DOMContentLoaded", function () {

    const modalElement = document.getElementById("formModal");
    const modal = new bootstrap.Modal(modalElement);

    // Open modal and load form
    document.querySelectorAll("[data-url]").forEach(button => {

        button.addEventListener("click", function (e) {

            e.preventDefault();

            document.getElementById("formModalLabel").textContent = this.dataset.name;

            fetch(this.dataset.url)
                .then(response => response.text())
                .then(html => {

                    document.getElementById("modal-body").innerHTML = html;

                    initializeSubmitButtons(document.getElementById("modal-body"));

                    bindForm();

                    modal.show();

                })
                .catch(error => console.error(error));

        });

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

});