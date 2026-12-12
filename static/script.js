// 1. Live search: hides products while the user types in the search box
var searchBox = document.getElementById("search");

if (searchBox) {
    searchBox.addEventListener("input", function () {
        var text = searchBox.value.toLowerCase();
        var cards = document.querySelectorAll(".product-card");

        for (var i = 0; i < cards.length; i++) {
            var name = cards[i].dataset.name.toLowerCase();
            if (name.includes(text)) {
                cards[i].style.display = "";
            } else {
                cards[i].style.display = "none";
            }
        }
    });
}

// 2. Ask for confirmation before removing an item from the cart
var confirmForms = document.querySelectorAll(".confirm-form");

for (var i = 0; i < confirmForms.length; i++) {
    confirmForms[i].addEventListener("submit", function (event) {
        var message = this.dataset.message;
        if (!confirm(message)) {
            event.preventDefault();
        }
    });
}

// 3. Checkout form: allow only digits in the phone number
var phoneInput = document.getElementById("phone");

if (phoneInput) {
    phoneInput.addEventListener("input", function () {
        phoneInput.value = phoneInput.value.replace(/[^0-9]/g, "");
    });
}
