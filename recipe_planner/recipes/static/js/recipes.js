
console.log("JavaScript ielādēts!");

function updateUnit(select) {
    const row = select.closest(".ingredient");
    const option = select.options[select.selectedIndex];

    row.querySelector(".unit").textContent =
        option.dataset.unit || "-";
}

function addIngredient() {
    const container = document.getElementById("ingredients");
    const row = container.children[0].cloneNode(true);

    row.querySelector("input").value = "";
    row.querySelector("select").selectedIndex = 0;
    row.querySelector(".unit").textContent = "-";

    container.appendChild(row);
}

function removeIngredient(button) {
    const container = document.getElementById("ingredients");

    if (container.children.length > 1) {
        button.closest(".ingredient").remove();
    }
}
