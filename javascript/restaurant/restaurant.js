let tablesContainer = document.getElementById("tablesContainer");
let menuContainer = document.getElementById("menuContainer");
let tableSearch = document.getElementById("tableSearch");
let menuSearch = document.getElementById("menuSearch");
const modal = document.getElementById("orderModal");
const closeModal = document.getElementById("closeModal");
const modalTitle = document.getElementById("modalTitle");
const orderList = document.getElementById("orderList");
const modalTotal = document.getElementById("modalTotal");
const generateBill = document.getElementById("generateBill");
let currentTable = null;

function renderMenu(menuItems) {
    menuContainer.innerHTML = "";
    menuItems.forEach((item) => {
        const card = document.createElement("div");
        card.classList.add("menu-card");
        card.draggable = true;
        card.innerHTML = `
        <div class="menu-header">
            <h3>${item.name}</h3>
            <span class="price">₹${item.price}</span>
        </div>
        <p class="category">${item.category}</p>`;
        card.addEventListener("dragstart", (event) => {
            event.dataTransfer.setData("itemId", item.id);
        });
        menuContainer.appendChild(card);
    });
}
renderMenu(menu);
function renderTables(tableItems) {
    tablesContainer.innerHTML = "";
    tableItems.forEach((table) => {
        const card = document.createElement("div");
        card.classList.add("table-card");
        const totalItems = table.orders.reduce((total, order) => {
            return total + order.quantity;
        }, 0);
        const totalPrice = table.orders.reduce((total, order) => {
            const menuItem = menu.find((item) => {
                return item.id === order.itemId;
            });
            return total + (menuItem.price * order.quantity);
        }, 0);
        card.innerHTML = `
            <h3>${table.name}</h3>
            <p>Total Items : ${totalItems}</p>
            <p>Total Price : ₹${totalPrice}</p>
        `;
        card.addEventListener("dragover", (event) => {
            event.preventDefault();
        });
        card.addEventListener("drop", (event) => {
            event.preventDefault();
            const itemId = Number(
                event.dataTransfer.getData("itemId")
            );
            const existingOrder = table.orders.find((order) => {
                return order.itemId === itemId;
            });
            if (existingOrder) {
                existingOrder.quantity++;
            } else {
                table.orders.push({
                    itemId: itemId,
                    quantity: 1
                });
            }
            renderTables(tables);
        });
        card.addEventListener("click", () => {
        openTableModal(table);
});
        tablesContainer.appendChild(card);
    });
}
renderTables(tables);
closeModal.addEventListener("click", () => {
    modal.style.display = "none";
});
function openTableModal(table){
    currentTable = table;
    modalTitle.textContent = table.name;
    orderList.innerHTML = "";
    table.orders.forEach((order)=>{
        const menuItem = menu.find(item=>item.id===order.itemId);
        const row = document.createElement("div");
        row.classList.add("order-row");
        row.innerHTML = `
        <div class="item-name">${menuItem.name}</div>
        <div class="quantity-controls">
        <button class="decrease">-</button>
        <div>${order.quantity}</div>
        <button class="increase">+</button>
        </div>
        <div class="item-price">₹${menuItem.price * order.quantity}</div>
        <button class="delete">Delete</button>`;
        const increaseBtn = row.querySelector(".increase");
        const decreaseBtn = row.querySelector(".decrease");
        const deleteBtn = row.querySelector(".delete");
        increaseBtn.addEventListener("click", () => { 
            order.quantity++; 
            renderTables(tables);
            openTableModal(table);
        });
        decreaseBtn.addEventListener("click", () => { 
            if(order.quantity > 1){ 
                order.quantity--; 
            } 
            renderTables(tables);
            openTableModal(table); 
        }); 
        deleteBtn.addEventListener("click", () => {
            table.orders = table.orders.filter(currentOrder => {
                 return currentOrder.itemId !== order.itemId; 
                }); 
            renderTables(tables); 
            openTableModal(table); 
        });
        orderList.appendChild(row);
    });
    const total = table.orders.reduce((sum,order)=>{
        const menuItem = menu.find(item=>item.id===order.itemId);
        return sum + (menuItem.price * order.quantity);
    },0);
    modalTotal.textContent = `Total : ₹${total}`;
    modal.style.display = "block";
}
generateBill.addEventListener("click", () => {
    const total = currentTable.orders.reduce((sum, order) => {
        const menuItem = menu.find(item => item.id === order.itemId);
        return sum + (menuItem.price * order.quantity);
    }, 0);
    alert(`Your Total Bill is ₹${total}\n\nThank you! Visit Again 😊`);
    currentTable.orders = [];
    renderTables(tables);
    modal.style.display = "none";
});
menuSearch.addEventListener("input", () => {
    const searchText = menuSearch.value.toLowerCase();
    const filteredMenu = menu.filter((item) => {
        return (
            item.name.toLowerCase().includes(searchText) ||
            item.category.toLowerCase().includes(searchText)
        );
    });
    renderMenu(filteredMenu);
});
tableSearch.addEventListener("input", () => {
    const searchText = tableSearch.value.toLowerCase();
    const filteredTables = tables.filter((table) => {
        return table.name.toLowerCase().includes(searchText);
    });
    renderTables(filteredTables);
});