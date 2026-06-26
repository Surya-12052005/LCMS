document.querySelectorAll("form").forEach(form => {
    form.addEventListener("submit", function () {
        const submitBtn = this.querySelector('button[type="submit"]');

        if (!submitBtn) return;

        const submittingText =
            submitBtn.dataset.submittingText || "Submitting...";

        submitBtn.disabled = true;
        submitBtn.textContent = submittingText;
    });
});