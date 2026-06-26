const starsWrap = document.getElementById("stars");
const ratingInput = document.getElementById("id_rating");
const ratingText = document.getElementById("ratingText");


const lowRatingFields = document.getElementById("lowRatingFields");
const fiveStarFields = document.getElementById("fiveStarFields");

let currentRating = parseFloat(ratingInput.value || "0") || 0;

function buildStars() {
    starsWrap.innerHTML = "";
    for (let i = 1; i <= 5; i++) {
        const star = document.createElement("div");
        star.className = "star";
        star.dataset.star = i;

        const fill = document.createElement("div");
        fill.className = "star-fill";
        star.appendChild(fill);

        star.addEventListener("mousemove", function (e) {
            const rect = star.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const value = x < rect.width / 2 ? i - 0.5 : i;
            paintStars(value);
        });

        star.addEventListener("mouseleave", function () {
            paintStars(currentRating);
        });

        star.addEventListener("click", function (e) {
            const rect = star.getBoundingClientRect();
            const x = e.clientX - rect.left;
            currentRating = x < rect.width / 2 ? i - 0.5 : i;
            ratingInput.value = currentRating.toFixed(1);
            ratingText.textContent =
                currentRating % 1 === 0
                    ? parseInt(currentRating)
                    : currentRating;
            paintStars(currentRating);
            toggleConditionalFields();
        });

        starsWrap.appendChild(star);
    }
    paintStars(currentRating);
    ratingText.textContent = currentRating
        ? currentRating % 1 === 0
            ? parseInt(currentRating)
            : currentRating
        : "0";
    toggleConditionalFields();
}

function paintStars(value) {
    const stars = document.querySelectorAll(".star");
    stars.forEach((star, index) => {
        const starIndex = index + 1;
        const fill = star.querySelector(".star-fill");

        if (value >= starIndex) {
            fill.style.width = "100%";
        } else if (value === starIndex - 0.5) {
            fill.style.width = "40%";
        } else {
            fill.style.width = "0%";
        }
    });
}

function toggleConditionalFields() {
    lowRatingFields.classList.add("hidden");
    fiveStarFields.classList.add("hidden");

    if (currentRating >= 0 && currentRating <= 2) {
        lowRatingFields.classList.remove("hidden");
    } else if (currentRating === 5) {
        fiveStarFields.classList.remove("hidden");
    }
}

buildStars();
