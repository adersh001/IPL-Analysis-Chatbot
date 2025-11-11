const chatBox = document.getElementById("chatBox");
const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");

function appendMessage(sender, message, isCode = false) {
  const msgDiv = document.createElement("div");
  msgDiv.classList.add("flex", "w-full");

  if (sender === "user") {
    msgDiv.classList.add("justify-end");
    msgDiv.innerHTML = `
      <div class="bg-indigo-600 text-white p-3 rounded-2xl rounded-br-none max-w-[70%] shadow-md whitespace-pre-line">
        ${message}
      </div>
    `;
  } else {
    msgDiv.classList.add("justify-start");
    msgDiv.innerHTML = `
      <div class="bg-gray-200 text-gray-900 p-3 rounded-2xl rounded-bl-none max-w-[70%] shadow-sm">
        ${isCode
          ? `<pre class="bg-gray-100 p-2 rounded-lg overflow-x-auto text-sm">${message}</pre>`
          : message}
      </div>
    `;
  }

  chatBox.appendChild(msgDiv);
  chatBox.scrollTo({ top: chatBox.scrollHeight, behavior: "smooth" });
}

async function sendMessage() {
  const question = questionInput.value.trim();
  if (!question) return;

  appendMessage("user", question);
  questionInput.value = "";
  questionInput.focus();

  appendMessage("bot", "⏳ Thinking...");

  try {
    const response = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });

    const data = await response.json();

    // Remove the "Thinking..." message
    chatBox.lastChild.remove();

    // appendMessage("bot", `💻 <b>Generated Code:</b>\n${data["generated_code:"]}`, true);
    appendMessage("bot", `📊 <b>Result:</b>\n${data["result:"]}`);
  } catch (err) {
    chatBox.lastChild.remove();
    appendMessage("bot", `❌ Error: ${err.message}`);
  }
}

askBtn.addEventListener("click", sendMessage);
questionInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") sendMessage();
});
