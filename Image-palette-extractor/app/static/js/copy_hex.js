document.addEventListener("DOMContentLoaded", () => {
    const swatches = document.querySelectorAll(".swatch-item");

    swatches.forEach((swatch) => {
        swatch.addEventListener("click", async () => {
            const hexCode = swatch.dataset.hex;
            const label = swatch.querySelector(".swatch-label");
            if (!hexCode || !label) return;

            try {
                await navigator.clipboard.writeText(hexCode);
                label.textContent = "Copied!";
                setTimeout(() => {
                    label.textContent = hexCode;
                }, 1200);
            } catch (err) {
                console.error("Failed to copy HEX code:", err);
            }
        });
    });
});
