document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("predictor-form");
    const submitBtn = document.getElementById("submit-btn");
    const inputs = form.querySelectorAll('input[type="number"]');

    // Highlight input border immediately if user enters a value outside min/max
    inputs.forEach((input) => {
        input.addEventListener("input", () => {
            if (input.value === "") {
                input.classList.remove("input-invalid");
                return;
            }

            const val = parseFloat(input.value);
            const min = parseFloat(input.min);
            const max = parseFloat(input.max);

            if (val < min || val > max) {
                input.classList.add("input-invalid");
            } else {
                input.classList.remove("input-invalid");
            }
        });
    });

    // Show loading state on submit to prevent double requests
    form.addEventListener("submit", () => {
        submitBtn.disabled = true;
        submitBtn.textContent = "Predicting...";
    });
});