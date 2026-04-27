const apiBase = "/api/items";
const aiBase = "/api/ai";
const list = document.getElementById("item-list");
const form = document.getElementById("item-form");
const input = document.getElementById("item-name");
const aiForm = document.getElementById("ai-form");
const aiInput = document.getElementById("ai-input");
const aiMessages = document.getElementById("ai-messages");

async function fetchItems() {
  const response = await fetch(apiBase);
  const items = await response.json();
  renderItems(items);
}

function appendAIMessage(text, sender) {
  const message = document.createElement("div");
  message.className = `ai-message ${sender}`;
  message.textContent = text;
  aiMessages.appendChild(message);
  aiMessages.scrollTop = aiMessages.scrollHeight;
}

async function askAI(message) {
  appendAIMessage(message, "user");
  const response = await fetch(aiBase, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });

  const data = await response.json();
  appendAIMessage(data.answer || "Sorry, I could not answer that.", "ai");
}

function renderItems(items) {
  list.innerHTML = items
    .map(item => `
      <li>
        <span>${item.name}</span>
        <button data-id="${item.id}" class="edit">Edit</button>
        <button data-id="${item.id}" class="delete">Delete</button>
      </li>
    `)
    .join("");
}

async function addItem(name) {
  await fetch(apiBase, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  fetchItems();
}

async function updateItem(id, name) {
  await fetch(`${apiBase}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  fetchItems();
}

async function deleteItem(id) {
  await fetch(`${apiBase}/${id}`, { method: "DELETE" });
  fetchItems();
}

form.addEventListener("submit", event => {
  event.preventDefault();
  const name = input.value.trim();
  if (!name) return;
  addItem(name);
  input.value = "";
});

aiForm.addEventListener("submit", event => {
  event.preventDefault();
  const message = aiInput.value.trim();
  if (!message) return;
  askAI(message);
  aiInput.value = "";
});

list.addEventListener("click", async event => {
  const id = event.target.dataset.id;
  if (!id) return;

  if (event.target.classList.contains("edit")) {
    const name = prompt("Edit item name:");
    if (name && name.trim()) {
      await updateItem(id, name.trim());
    }
  }

  if (event.target.classList.contains("delete")) {
    await deleteItem(id);
  }
});

fetchItems();
