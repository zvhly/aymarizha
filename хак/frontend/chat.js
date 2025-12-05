// frontend/chat.js
let chatPanelVisible = false;
let currentUniversity = window.currentUniversity || null;

function toggleChatPanel() {
  const panel = document.getElementById("chat-panel");
  if (!panel) return;
  chatPanelVisible = !chatPanelVisible;
  panel.style.display = chatPanelVisible ? "flex" : "none";
}

function addChatMessage(text, sender) {
  const container = document.querySelector(".chat-messages");
  if (!container) return;
  const div = document.createElement("div");
  div.classList.add("chat-message", sender);
  div.textContent = (sender === "user" ? "Вы: " : "Q.inst: ") + text;
  container.appendChild(div);
  container.scrollTop = container.scrollHeight;
}

async function sendChatMessage() {
  const input = document.getElementById("chat-input");
  if (!input) return;
  const text = input.value.trim();
  if (!text) return;

  addChatMessage(text, "user");
  input.value = "";

  addChatMessage("Думаю над ответом…", "bot");
  const container = document.querySelector(".chat-messages");
  const thinkingNode = container.lastChild;

  try {
    const resp = await fetch("http://localhost:8000/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: text,
        current_university: currentUniversity,
      }),
    });

    const data = await resp.json();
    container.removeChild(thinkingNode);
    addChatMessage(data.reply, "bot");
  } catch (e) {
    console.error(e);
    container.removeChild(thinkingNode);
    addChatMessage("Сервер недоступен. Убедитесь, что запущен backend (uvicorn).", "bot");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const botBtn = document.getElementById("assistant-btn");
  if (botBtn) botBtn.addEventListener("click", toggleChatPanel);

  const sendBtn = document.getElementById("chat-send");
  if (sendBtn) sendBtn.addEventListener("click", sendChatMessage);

  const input = document.getElementById("chat-input");
  if (input) {
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") sendChatMessage();
    });
  }

  const messages = document.querySelector(".chat-messages");
  if (messages && messages.children.length === 0) {
    addChatMessage(
      "Привет! Я ИИ-консультант Q.inst. Примеры вопросов:\n" +
        "• Хочу на IT в Алматы, какие университеты выбрать?\n" +
        "• Я сдаю физику и математику, какие направления в МУИТ?\n" +
        "• Чем отличается программа Информационные системы в КБТУ и AITU?",
      "bot"
    );
  }
});
