// Validation du formulaire d'ajout côté client
document.addEventListener("DOMContentLoaded", function () {
    const addForm = document.getElementById("addForm");
    const titleInput = document.getElementById("title");
    const errorBox = document.getElementById("clientError");

    addForm.addEventListener("submit", function (e) {
        if (titleInput.value.trim() === "") {
            e.preventDefault();
            errorBox.textContent = "Le champ ne doit pas être vide (JavaScript).";
        }
    });

    // Confirmation avant suppression
    document.querySelectorAll(".deleteForm").forEach(form => {
        form.addEventListener("submit", function (e) {
            if (!confirm("Voulez-vous vraiment supprimer cette tâche ?")) {
                e.preventDefault();
            }
        });
    });
});
