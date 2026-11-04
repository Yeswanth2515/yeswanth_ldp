const baseUrl = "/database-web-app";

let products = [];
let categories = [];
function showSection(section, button) {

    document.querySelectorAll(".section")
        .forEach(s => s.classList.add("hidden"));

    document.getElementById(section)
        .classList.remove("hidden");

    document.querySelectorAll(".nav")
        .forEach(b => b.classList.remove("active"));

    button.classList.add("active");

    document.getElementById("title").textContent =
        section.charAt(0).toUpperCase() + section.slice(1);

    document.getElementById("description").textContent =
        section === "home"
            ? "Manage your products and categories"
            : "Manage your " + section;
}


function openPage(section) {

    const buttons = document.querySelectorAll(".nav");

    showSection(
        section,
        section === "products" ? buttons[1] : buttons[2]
    );
}
async function loadCategories() {

    const response =
        await fetch(baseUrl + "/categories");

    categories = await response.json();

    displayCategories();
    fillCategorySelect();
}


function displayCategories() {

    const table =
        document.getElementById("categoryTable");

    table.innerHTML = "";

    categories.forEach(category => {

        table.innerHTML += `
            <tr>
                <td>${category.id}</td>
                <td>${category.name}</td>
                <td>
                    <button class="edit"
                        onclick="editCategory(${category.id})">
                        Edit
                    </button>
                </td>
            </tr>
        `;
    });
}


function fillCategorySelect() {

    const select =
        document.getElementById("categorySelect");

    select.innerHTML =
        "<option value=''>Select Category</option>";

    categories.forEach(category => {

        select.innerHTML += `
            <option value="${category.id}">
                ${category.name}
            </option>
        `;
    });
}
async function loadProducts() {

    const response =
        await fetch(baseUrl + "/products");

    products = await response.json();

    displayProducts();
}


function displayProducts() {

    const table =
        document.getElementById("productTable");

    table.innerHTML = "";

    products.forEach(product => {

        table.innerHTML += `
            <tr>
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td>Rs ${product.price}</td>
                <td>${product.categoryName}</td>
                <td>
                    <button class="edit"
                        onclick="editProduct(${product.id})">
                        Edit
                    </button>

                    <button class="delete"
                        onclick="deleteProduct(${product.id})">
                        Delete
                    </button>
                </td>
            </tr>
        `;
    });
}
function openProductModal(product = null) {

    document.getElementById("productModal")
        .classList.remove("hidden");

    if (product) {

        document.getElementById("productModalTitle")
            .textContent = "Edit Product";

        document.getElementById("productButton")
            .textContent = "Update Product";

        document.getElementById("productId")
            .value = product.id;

        document.getElementById("productName")
            .value = product.name;

        document.getElementById("productPrice")
            .value = product.price;

        document.getElementById("categorySelect")
            .value = product.categoryId;

    } else {

        document.getElementById("productModalTitle")
            .textContent = "Add Product";

        document.getElementById("productButton")
            .textContent = "Add Product";

        document.getElementById("productId")
            .value = "";

        document.getElementById("productName")
            .value = "";

        document.getElementById("productPrice")
            .value = "";

        document.getElementById("categorySelect")
            .value = "";
    }
}


function closeProductModal() {

    document.getElementById("productModal")
        .classList.add("hidden");
}


async function saveProduct(event) {

    event.preventDefault();

    const id =
        document.getElementById("productId").value;

    const product = {
        name: document.getElementById("productName").value,
        price: Number(
            document.getElementById("productPrice").value
        ),
        categoryId: Number(
            document.getElementById("categorySelect").value
        )
    };

    const url =
        id
            ? baseUrl + "/products/" + id
            : baseUrl + "/products";

    const method =
        id ? "PUT" : "POST";

    const response =
        await fetch(url, {
            method: method,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(product)
        });

    if (!response.ok) {
        alert("Operation failed");
        return;
    }

    closeProductModal();
    await loadProducts();

    alert(
        id
            ? "Product updated successfully"
            : "Product added successfully"
    );
}


async function editProduct(id) {

    const response =
        await fetch(baseUrl + "/products/" + id);

    const product =
        await response.json();

    openProductModal(product);
}


async function deleteProduct(id) {

    if (!confirm("Delete this product?")) {
        return;
    }

    const response =
        await fetch(
            baseUrl + "/products/" + id,
            {
                method: "DELETE"
            }
        );

    if (!response.ok) {
        alert("Failed to delete product");
        return;
    }

    await loadProducts();

    alert("Product deleted successfully");
}
function openCategoryModal(category = null) {

    document.getElementById("categoryModal")
        .classList.remove("hidden");

    if (category) {

        document.getElementById("categoryModalTitle")
            .textContent = "Edit Category";

        document.getElementById("categoryButton")
            .textContent = "Update Category";

        document.getElementById("categoryId")
            .value = category.id;

        document.getElementById("categoryName")
            .value = category.name;

    } else {

        document.getElementById("categoryModalTitle")
            .textContent = "Add Category";

        document.getElementById("categoryButton")
            .textContent = "Add Category";

        document.getElementById("categoryId")
            .value = "";

        document.getElementById("categoryName")
            .value = "";
    }
}


function closeCategoryModal() {

    document.getElementById("categoryModal")
        .classList.add("hidden");
}


async function saveCategory(event) {

    event.preventDefault();

    const id =
        document.getElementById("categoryId").value;

    const category = {
        name: document.getElementById("categoryName").value
    };

    const url =
        id
            ? baseUrl + "/categories/" + id
            : baseUrl + "/categories";

    const method =
        id ? "PUT" : "POST";

    const response =
        await fetch(url, {
            method: method,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(category)
        });

    if (!response.ok) {
        alert("Operation failed");
        return;
    }

    closeCategoryModal();
    await loadCategories();

    alert(
        id
            ? "Category updated successfully"
            : "Category added successfully"
    );
}


function editCategory(id) {

    const category =
        categories.find(c => c.id === id);

    openCategoryModal(category);
}
async function start() {

    await loadCategories();
    await loadProducts();
}

start();