
function updateProgress() {

    const checkboxes = document.querySelectorAll(
        ".shopping-checkbox"
    );

    let checked = 0;

    checkboxes.forEach(checkbox => {

        const row = checkbox.closest("tr");

        if (checkbox.checked) {
            checked++;
            row.style.textDecoration = "line-through";
            row.style.opacity = "0.5";
        } else {
            row.style.textDecoration = "none";
            row.style.opacity = "1";
        }

    });

    const total = checkboxes.length;

    const percent = total > 0
        ? (checked / total) * 100
        : 0;

    document.getElementById("shoppingProgress").value = percent;

    document.getElementById("progressText").textContent =
        `Iegādāti ${checked} no ${total} produktiem`;

    document.getElementById("completedMessage").hidden =
        total === 0 || checked !== total;
}


function resetShopping() {

    const checkboxes = document.querySelectorAll(
        ".shopping-checkbox"
    );

    checkboxes.forEach(checkbox => {
        checkbox.checked = false;
    });

    updateProgress();
}


if (document.getElementById("shoppingProgress")) {
    updateProgress();
}
