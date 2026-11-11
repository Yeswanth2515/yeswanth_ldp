
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("sendButton");
const chatArea = document.getElementById("chatArea");

function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

function formatAnswer(text) {
    const escaped = escapeHtml(text || "");
    const lines = escaped.split(/\r?\n/);

    let html = "";
    let inList = false;

    for (const rawLine of lines) {
        const line = rawLine.trim();
        const match = line.match(/^(?:\d+\.|[-*])\s+(.+)$/);

        if (match) {
            if (!inList) {
                html += "<ul>";
                inList = true;
            }

            html += `<li>${match[1].replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")}</li>`;
        } else {
            if (inList) {
                html += "</ul>";
                inList = false;
            }

            if (line) {
                html += `<p>${line.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")}</p>`;
            }
        }
    }

    if (inList) html += "</ul>";

    return html || "<p>No answer was returned.</p>";
}

function addMessage(role, text, extra = null) {
    welcome.hidden = true;

    const row = document.createElement("div");
    row.className = `message ${role}`;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = role === "user" ? "Y" : "R";

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.innerHTML = formatAnswer(text);

    if (extra && (extra.sql || extra.result)) {
        const details = document.createElement("details");
        details.className = "details";

        const summary = document.createElement("summary");
        summary.textContent = "View SQL and database result";

        const pre = document.createElement("pre");
        pre.textContent =
            `SQL:\n${extra.sql || ""}\n\nDatabase result:\n${extra.result || ""}`;

        details.append(summary, pre);
        bubble.appendChild(details);
    }

    row.append(avatar, bubble);
    messages.appendChild(row);

    chatArea.scrollTop = chatArea.scrollHeight;

    return row;
}

// Restore previous conversation when the page loads.
async function loadChatHistory() {
    try {
        const response = await fetch("/api/history");

        if (!response.ok) return;

        const data = await response.json();

        if (data.history && data.history.length > 0) {
            data.history.forEach(item => {
                addMessage("user", item.question);
                addMessage("assistant", item.answer);
            });
        }
    } catch (error) {
        console.error("Unable to load chat history:", error);
    }
}

async function sendMessage(message) {
    addMessage("user", message);

    sendButton.disabled = true;
    messageInput.disabled = true;

    const loadingRow = addMessage(
        "assistant",
        "Thinking and querying your database..."
    );

    loadingRow.querySelector(".bubble").classList.add("typing");

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        loadingRow.remove();

        if (!response.ok) {
            addMessage("assistant", data.error || "Something went wrong.");

            if (data.detail) {
                const lastBubble =
                    messages.lastElementChild?.querySelector(".bubble");

                if (lastBubble) {
                    const p = document.createElement("p");
                    p.className = "meta";
                    p.textContent = data.detail;
                    lastBubble.appendChild(p);
                }
            }
        } else {
            addMessage("assistant", data.answer, data);
        }

    } catch (error) {
        loadingRow.remove();

        addMessage(
            "assistant",
            "Unable to reach the chatbot server. Make sure Flask is running."
        );

    } finally {
        sendButton.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

chatForm.addEventListener("submit", event => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message || sendButton.disabled) return;

    messageInput.value = "";
    messageInput.style.height = "auto";

    sendMessage(message);
});

messageInput.addEventListener("input", () => {
    messageInput.style.height = "auto";

    messageInput.style.height =
        `${Math.min(messageInput.scrollHeight, 140)}px`;
});

messageInput.addEventListener("keydown", event => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});

document.querySelectorAll("[data-prompt]").forEach(button => {
    button.addEventListener("click", () => {
        messageInput.value = button.dataset.prompt;
        chatForm.requestSubmit();
    });
});

document.getElementById("newChatButton").addEventListener("click", async () => {
    try {
        await fetch("/api/reset", {
            method: "POST"
        });

        messages.innerHTML = "";
        welcome.hidden = false;
        messageInput.focus();

    } catch (error) {
        console.error("Unable to reset conversation:", error);
    }
});

// Load previous messages when the page opens.
loadChatHistory();
