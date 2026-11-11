const activeAgent = window.ACTIVE_AGENT;
const agents = window.AGENTS || {};

const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("messages");
const sendButton = document.getElementById("send-button");

const CHAT_STORAGE_PREFIX = "multi-agent-chat-";

// Keep each agent's chat while navigating between agent pages.
// A full browser refresh intentionally clears all agent chat histories.
const navigationEntry = performance.getEntriesByType("navigation")[0];
if (navigationEntry?.type === "reload") {
    try {
        for (let index = sessionStorage.length - 1; index >= 0; index -= 1) {
            const key = sessionStorage.key(index);
            if (key?.startsWith(CHAT_STORAGE_PREFIX)) {
                sessionStorage.removeItem(key);
            }
        }
    } catch (error) {
        console.warn("Could not clear the previous chat session.", error);
    }
}

function getChatStorageKey(agentName) {
    return `${CHAT_STORAGE_PREFIX}${agentName}`;
}

function saveChatHistory() {
    if (!activeAgent || !messages) {
        return;
    }

    const history = [];

    messages.querySelectorAll(".message").forEach((message) => {
        if (message.classList.contains("result-message")) {
            const steps = Array.from(message.querySelectorAll(".agent-card")).map((card) => ({
                agent: card.querySelector(".agent-card-name")?.textContent || "Agent",
                output: card.querySelector(".agent-card-body")?.textContent || "",
            }));

            const finalCard = message.querySelector(".final-card");

            history.push({
                type: "result",
                steps,
                final: finalCard
                    ? {
                        agent: finalCard.querySelector(".final-card-name")?.textContent || "Final Response",
                        output: finalCard.querySelector(".final-card-body")?.textContent || "",
                    }
                    : null,
            });
        } else {
            history.push({
                type: "message",
                role: message.classList.contains("user") ? "user" : "assistant",
                label: message.querySelector(".message-label")?.textContent || "AGENT",
                text: message.querySelector(".bubble p")?.textContent || "",
            });
        }
    });

    try {
        sessionStorage.setItem(
            getChatStorageKey(activeAgent),
            JSON.stringify(history)
        );
    } catch (error) {
        console.warn("Could not save this agent's chat history.", error);
    }
}

function renderMessage(role, text, label) {
    const wrapper = document.createElement("div");
    wrapper.className = `message ${role}`;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = role === "user" ? "YOU" : "AI";

    const bubble = document.createElement("div");
    bubble.className = "bubble";

    const messageLabel = document.createElement("div");
    messageLabel.className = "message-label";
    messageLabel.textContent = label;

    const body = document.createElement("p");
    body.className = role === "assistant" ? "agent-output" : "";
    body.textContent = text;

    bubble.appendChild(messageLabel);
    bubble.appendChild(body);
    wrapper.appendChild(avatar);
    wrapper.appendChild(bubble);

    messages.appendChild(wrapper);
    messages.scrollTop = messages.scrollHeight;
}

function renderAgentResult(result) {
    const wrapper = document.createElement("div");
    wrapper.className = "message assistant result-message";

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "AI";

    const content = document.createElement("div");
    content.className = "agent-results";

    const steps = Array.isArray(result?.steps) ? result.steps : [];

    steps.forEach((step) => {
        const card = document.createElement("details");
        card.className = "agent-card";

        const summary = document.createElement("summary");

        const name = document.createElement("span");
        name.className = "agent-card-name";
        name.textContent = step.agent || "Agent";

        const hint = document.createElement("span");
        hint.className = "agent-card-hint";
        hint.textContent = "Click to expand";

        summary.appendChild(name);
        summary.appendChild(hint);

        const body = document.createElement("div");
        body.className = "agent-card-body";
        body.textContent = step.output || "";

        card.appendChild(summary);
        card.appendChild(body);
        content.appendChild(card);
    });

    if (result?.final) {
        const finalCard = document.createElement("div");
        finalCard.className = "final-card";

        const finalHeader = document.createElement("div");
        finalHeader.className = "final-card-header";

        const finalName = document.createElement("span");
        finalName.className = "final-card-name";
        finalName.textContent = result.final.agent || "Final Response";

        const finalBadge = document.createElement("span");
        finalBadge.className = "final-badge";
        finalBadge.textContent = "FINAL";

        finalHeader.appendChild(finalName);
        finalHeader.appendChild(finalBadge);

        const finalBody = document.createElement("div");
        finalBody.className = "final-card-body";
        finalBody.textContent = result.final.output || "";

        finalCard.appendChild(finalHeader);
        finalCard.appendChild(finalBody);
        content.appendChild(finalCard);
    }

    wrapper.appendChild(avatar);
    wrapper.appendChild(content);
    messages.appendChild(wrapper);
    messages.scrollTop = messages.scrollHeight;
}

function addMessage(role, text, label) {
    renderMessage(role, text, label);
    saveChatHistory();
}

function addAgentResult(result) {
    renderAgentResult(result);
    saveChatHistory();
}

function restoreChatHistory() {
    if (!activeAgent || !messages) {
        return;
    }

    try {
        const savedHistory = sessionStorage.getItem(getChatStorageKey(activeAgent));
        if (!savedHistory) {
            return;
        }

        const history = JSON.parse(savedHistory);
        if (!Array.isArray(history) || history.length === 0) {
            return;
        }

        messages.replaceChildren();

        history.forEach((entry) => {
            if (!entry) {
                return;
            }

            if (entry.type === "result") {
                renderAgentResult(entry);
                return;
            }

            if (
                entry.type === "message" &&
                ["user", "assistant"].includes(entry.role) &&
                typeof entry.text === "string"
            ) {
                renderMessage(
                    entry.role,
                    entry.text,
                    entry.label || "AGENT"
                );
            }
        });
    } catch (error) {
        console.warn("Could not restore this agent's chat history.", error);
    }
}

function setLoading(loading) {
    sendButton.disabled = loading;
    input.disabled = loading;
    sendButton.querySelector("span:first-child").textContent =
        loading ? "Running..." : "Send";
}

restoreChatHistory();

form?.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (!activeAgent) {
        return;
    }

    const message = input.value.trim();
    if (!message) {
        return;
    }

    addMessage("user", message, "YOU");
    input.value = "";
    setLoading(true);

    try {
        const response = await fetch(`/api/chat/${activeAgent}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ message }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.details || data.error || "Request failed.");
        }

        addAgentResult(data.result);
    } catch (error) {
        addMessage("assistant", `Error: ${error.message}`, "SYSTEM");
    } finally {
        setLoading(false);
        input.focus();
    }
});

input?.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        form.requestSubmit();
    }
});
