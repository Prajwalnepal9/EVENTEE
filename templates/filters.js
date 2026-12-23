const filterButtons = document.querySelectorAll(
    ".filter-button"
);

filterButtons.forEach(button => {

    button.addEventListener("click", function () {

        filterButtons.forEach(item => {
            item.classList.remove("active");
        });

        this.classList.add("active");

    });

});