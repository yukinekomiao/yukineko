const chatPanel = document.getElementById("chatPanel");
const chatMsgs = document.getElementById("chatMsgs");
const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatSend = document.getElementById("chatSend");

document.getElementById("chatBtn").onclick = () => {
  chatPanel.hidden = !chatPanel.hidden;
};

document.getElementById("chatClose").onclick = () => {
  chatPanel.hidden = true;
};

// 加一条消息，mine=true 是自己说的
function addMsg(text, mine) {
  const p = document.createElement("p");
  p.className = mine ? "msg-me" : "msg-ai";
  p.textContent = text;
  chatMsgs.appendChild(p);
  chatMsgs.scrollTop = chatMsgs.scrollHeight;
  return p;
}

chatForm.onsubmit = async (e) => {
  // 不写这句，提交完页面会整个刷新
  e.preventDefault();

  const q = chatInput.value.trim();
  if (!q) return;

  addMsg(q, true);
  chatInput.value = "";
  chatSend.disabled = true;

  const waiting = addMsg("…", false);

  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: q }),
    });
    const json = await res.json();
    waiting.textContent = json.result ? json.data : json.msg;
  } catch (err) {
    waiting.textContent = "连不上了，稍后再试";
  } finally {
    chatSend.disabled = false;
    chatInput.focus();
  }
};
