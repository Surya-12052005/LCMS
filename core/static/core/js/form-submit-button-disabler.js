function initializeSubmitButtons(container = document) {
    container.querySelectorAll("form").forEach(form => {

        if (form.dataset.submitInitialized) {
            return;
        }

        form.dataset.submitInitialized = "true";

        form.addEventListener("submit", function () {

            const submitBtn = this.querySelector('button[type="submit"]');

            if (!submitBtn) return;

            submitBtn.disabled = true;
            submitBtn.textContent =
                submitBtn.dataset.submittingText || "Submitting...";

        });

    });
}

document.addEventListener("DOMContentLoaded", function () {
    initializeSubmitButtons();
});