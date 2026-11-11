const form = document.getElementById('chatForm');
const input = document.getElementById('messageInput');
const messages = document.getElementById('messages');
const welcome = document.getElementById('welcome');
const sendButton = document.getElementById('sendButton');

function addMessage(role, text, sources = []) {
  const row = document.createElement('div');
  row.className = `message ${role}`;
  const avatar = document.createElement('div');
  avatar.className = 'avatar';
  avatar.textContent = role === 'user' ? 'YOU' : 'AI';
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  if (role === 'user') { row.append(bubble, avatar); }
  else { row.append(avatar, bubble); }
  messages.appendChild(row);

  if (role === 'assistant' && sources.length) {
    const sourceRow = document.createElement('div');
    sourceRow.className = 'sources';
    sources.forEach(source => {
      const chip = document.createElement('span');
      chip.className = 'source-chip';
      chip.textContent = source.label;
      sourceRow.appendChild(chip);
    });
    messages.appendChild(sourceRow);
  }
  row.scrollIntoView({ behavior: 'smooth', block: 'end' });
}

async function sendMessage(message) {
  const question = message.trim();
  if (!question || sendButton.disabled) return;
  welcome.hidden = true;
  addMessage('user', question);
  input.value = '';
  input.style.height = 'auto';
  sendButton.disabled = true;
  const typing = document.createElement('div');
  typing.className = 'typing';
  typing.textContent = 'Searching documents and preparing an answer…';
  messages.appendChild(typing);
  typing.scrollIntoView({ behavior: 'smooth', block: 'end' });

  try {
    const response = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: question })
    });
    const data = await response.json();
    typing.remove();
    if (!response.ok) throw new Error(data.error || 'The request failed.');
    addMessage('assistant', data.answer, data.sources || []);
  } catch (error) {
    typing.remove();
    addMessage('assistant', `Sorry, something went wrong. ${error.message}`);
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener('submit', event => {
  event.preventDefault();
  sendMessage(input.value);
});
input.addEventListener('input', () => {
  input.style.height = 'auto';
  input.style.height = `${Math.min(input.scrollHeight, 140)}px`;
});
input.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
document.querySelectorAll('[data-question]').forEach(button => {
  button.addEventListener('click', () => sendMessage(button.dataset.question));
});
document.getElementById('newChat').addEventListener('click', () => {
  messages.replaceChildren();
  welcome.hidden = false;
  input.value = '';
  input.focus();
});
