const searchInput = document.querySelector(
    'input[name="q"]'
);

if (searchInput) {

    searchInput.addEventListener("input", function () {

        console.log("Searching:", this.value);

    });

}