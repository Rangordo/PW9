
// ============================================================
// CYBERNEWS - SEARCH AND CATEGORY FILTERS
// ============================================================


// CONFIGURATION

const searchInput = document.getElementById("article-search");

const filterButtons = document.querySelectorAll(
    "[data-category-filter]"
);

const articleCards = document.querySelectorAll(".news-card");

const noResults = document.getElementById("no-results");

let activeCategory = "all";


// FUNCTIONS

function filterArticles() {

    const searchTerm = searchInput.value.trim().toLowerCase();

    let visibleArticles = 0;

    articleCards.forEach(article => {

        const articleText = article.textContent.toLowerCase();

        const articleCategory = article.dataset.category;

        const matchesSearch = articleText.includes(searchTerm);

        const matchesCategory =
            activeCategory === "all" ||
            articleCategory === activeCategory;

        const shouldDisplay = matchesSearch && matchesCategory;

        article.hidden = !shouldDisplay;

        if (shouldDisplay) {
            visibleArticles++;
        }

    });

    noResults.hidden = visibleArticles > 0;

}


// EVENT LISTENERS

searchInput.addEventListener("input", filterArticles);


filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        activeCategory = button.dataset.categoryFilter;

        filterButtons.forEach(filterButton => {

            const isActive = filterButton === button;

            filterButton.classList.toggle("active", isActive);

            filterButton.setAttribute(
                "aria-pressed",
                String(isActive)
            );

        });

        filterArticles();

    });

});


// INITIALIZATION

filterArticles();
