
const queryInput = document.getElementById("query");
const maxLaptopInput = document.getElementById("maxLaptop");
const retrievalCountInput = document.getElementById("retrievalCount");
const searchButton = document.getElementById("searchButton");
const resultsSection = document.getElementById("resultsSection");
const resultsGrid = document.getElementById("resultsGrid");
const resultCount = document.getElementById("resultCount");
const emptyState = document.getElementById("emptyState");
const loadingState = document.getElementById("loadingState");
const errorMessage = document.getElementById("errorMessage");
const detailsModal = document.getElementById("detailsModal");
const modalTitle = document.getElementById("modalTitle");
const jsonContent = document.getElementById("jsonContent");
const closeModalButton = document.getElementById("closeModal");
const copyJsonButton = document.getElementById("copyJson");

let currentJson = "";

function formatPrice(value) {
    const number = Number(value);
    if (!Number.isFinite(number)) return "Price unavailable";
    return `₹${number.toLocaleString("en-IN")}`;
}

function displayValue(value, suffix = "") {
    if (value === null || value === undefined || value === "") return null;
    return `${value}${suffix}`;
}

function getLaptopModel(details) {
    // Prefer the model field when it contains only the model name.
    const model = details.model;

    if (model) {
        return String(model).split(". Category:")[0].trim();
    }

    // Otherwise extract the model name from page_content.
    const description = details.page_content || "";
    return description.split(". Category:")[0].trim()
        || `${details.brand || "Laptop"} product`;
}

function getLaptopDescription(details) {
    const description = details.page_content || "";

    // Remove the model name from the beginning.
    const categoryIndex = description.indexOf(". Category:");

    if (categoryIndex !== -1) {
        return description.substring(categoryIndex + 2).trim();
    }

    return details.device_category
        ? `Category: ${details.device_category}`
        : "Laptop";
}

function createLaptopCard(laptop, index) {
    const details = laptop.details;
    const card = document.createElement("button");

    card.type = "button";
    card.className = "laptop-card";

    const title = getLaptopModel(details);
    const description = getLaptopDescription(details);

    card.setAttribute("aria-label", `View details for ${title}`);

    const specs = [
        displayValue(details.ram_gb, " GB RAM"),
        displayValue(details.storage_gb, " GB storage"),
        displayValue(details.cpu_family),
        displayValue(details.gpu_type),
    ].filter(Boolean);

    const score = Number(laptop.reranker_score);
    const scoreText = Number.isFinite(score)
        ? `Rank score ${score.toFixed(2)}`
        : "Reranked";

    card.innerHTML = `
        <div class="card-top">
            <span class="card-brand">
                ${escapeHtml(details.brand || "Laptop")}
            </span>
            <span class="score-pill">
                ${escapeHtml(scoreText)}
            </span>
        </div>

        <h3>${escapeHtml(title)}</h3>

        <p class="card-description">
            ${escapeHtml(description)}
        </p>

        <div class="spec-list">
            ${specs.map(spec =>
                `<span class="spec-chip">${escapeHtml(spec)}</span>`
            ).join("")}
        </div>

        <div class="card-bottom">
            <span class="price">
                ${escapeHtml(formatPrice(details.price))}
            </span>
            <span class="view-details">View Full Details →</span>
        </div>
    `;

    card.addEventListener("click", () => openDetails(laptop, title));

    return card;
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}

function openDetails(laptop, title) {
    currentJson = JSON.stringify(laptop.details, null, 2);
    modalTitle.textContent = title;
    jsonContent.textContent = currentJson;
    detailsModal.classList.remove("hidden");
}

function closeDetails() {
    detailsModal.classList.add("hidden");
}

async function searchLaptops() {
    const query = queryInput.value.trim();

    if (!query) {
        showError("Please describe the laptop you are looking for.");
        queryInput.focus();
        return;
    }

    const maxLaptop = Number(maxLaptopInput.value);
    const retrievalCount = Number(retrievalCountInput.value);

    if (!Number.isInteger(maxLaptop) || !Number.isInteger(retrievalCount)) {
        showError("Both retrieval counts must be whole numbers.");
        return;
    }

    setLoading(true);
    clearError();
    resultsGrid.replaceChildren();
    resultsSection.classList.add("hidden");
    emptyState.classList.add("hidden");

    try {
        const response = await fetch("/api/search", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                query,
                max_laptop: maxLaptop,
                top_k_retrieval: retrievalCount,
            }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Search failed.");
        }

        resultCount.textContent =
            `${data.count} result${data.count === 1 ? "" : "s"}`;

        if (data.laptops.length === 0) {
            emptyState.classList.remove("hidden");
            showError("No matching laptops were returned from the catalog.");
            return;
        }

        data.laptops.forEach((laptop, index) => {
            resultsGrid.appendChild(createLaptopCard(laptop, index));
        });

        resultsSection.classList.remove("hidden");

    } catch (error) {
        showError(error.message || "Something went wrong while searching.");
        emptyState.classList.remove("hidden");

    } finally {
        setLoading(false);
    }
}

function setLoading(isLoading) {
    loadingState.classList.toggle("hidden", !isLoading);
    searchButton.disabled = isLoading;

    searchButton.innerHTML = isLoading
        ? "Searching..."
        : 'Find laptops <span>→</span>';
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

function clearError() {
    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
}

searchButton.addEventListener("click", searchLaptops);

queryInput.addEventListener("keydown", event => {
    if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
        searchLaptops();
    }
});

closeModalButton.addEventListener("click", closeDetails);

detailsModal.addEventListener("click", event => {
    if (event.target.dataset.close === "true") {
        closeDetails();
    }
});

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeDetails();
    }
});

copyJsonButton.addEventListener("click", async () => {
    try {
        await navigator.clipboard.writeText(currentJson);
        copyJsonButton.textContent = "Copied!";

        setTimeout(() => {
            copyJsonButton.textContent = "Copy JSON";
        }, 1400);

    } catch {
        copyJsonButton.textContent = "Copy unavailable";
    }
});
