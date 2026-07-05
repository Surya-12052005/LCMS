document.querySelectorAll(".delete-btn").forEach(button => {
    button.addEventListener("click", function (e) {
        e.stopPropagation();
        const deleteUrl = this.dataset.deleteUrl;
        const objectName = this.dataset.objectName;
        const form = document.getElementById("delete-form");
        
        if(form) { form.action = deleteUrl; }
        
        const nameEl = document.getElementById("object-name");
        
        if(nameEl) { nameEl.textContent = objectName; }
    });
});