document.getElementById("btn").onclick = async () =>{
       const post_id = document.getElementById("btn").dataset.id;
       const res = await fetch(`/post/${post_id}/summay`);
       const data = await res.json();
       if(data.result){
         document.getElementById("sumBox").textContent = data.data;
       }
}

// ---- 评论 ----
const cmForm    = document.getElementById("cmForm");
const cmInput   = document.getElementById("cmInput");
const cmSend    = document.getElementById("cmSend");
const cmMsg     = document.getElementById("cmMsg");
const cmList    = document.getElementById("cmList");
const cmCount   = document.getElementById("cmCount");
const cmParent  = document.getElementById("cmParent");
const cmReplyTip = document.getElementById("cmReplyTip");
const cmReplyTo  = document.getElementById("cmReplyTo");

const meName = document.querySelector(".user").textContent.trim();

function stamp() {
  const now = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())} `
       + `${pad(now.getHours())}:${pad(now.getMinutes())}`;
}

function cmNode(text) {
  const box = document.createElement("div");
  box.className = "cm-reply";

  const head = document.createElement("p");
  head.className = "cm-head";
  const user = document.createElement("span");
  user.className = "cm-user";
  user.textContent = meName;
  const time = document.createElement("span");
  time.className = "cm-time";
  time.textContent = stamp();
  head.append(user, time);

  const body = document.createElement("p");
  body.className = "cm-body";
  body.textContent = text;

  box.append(head, body);
  return box;
}

// 点「回复」：记下要回复谁
cmList.addEventListener("click", (e) => {
  const btn = e.target.closest(".cm-reply-btn");
  if (!btn) return;
  cmParent.value = btn.dataset.id;
  cmReplyTo.textContent = btn.dataset.name;
  cmReplyTip.hidden = false;
  cmInput.placeholder = `回复 ${btn.dataset.name}…`;
  cmInput.focus();
});

document.getElementById("cmCancel").onclick = () => {
  cmParent.value = "";
  cmReplyTip.hidden = true;
  cmInput.placeholder = "说点什么…";
};

cmForm.onsubmit = async (e) => {
  e.preventDefault();
  const content = cmInput.value.trim();
  cmMsg.textContent = "";

  if (!content) {
    cmMsg.textContent = "说点什么再发";
    return;
  }

  const postId = Number(cmForm.dataset.post);
  const parentId = cmParent.value ? Number(cmParent.value) : null;
  cmSend.disabled = true;

  try {
    const res = await fetch("/post/addComment", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ post_id: postId, content: content, parent_id: parentId }),
    });
    const json = await res.json();

    if (!json.result) {
      cmMsg.textContent = json.msg || "发送失败";
      return;
    }

    if (parentId !== null) {
      // 回复：插到那条评论下面
      const box = cmList.querySelector(`.cm-item[data-id="${parentId}"] .cm-replies`);
      if (box) {
        box.appendChild(cmNode(content));
        box.lastElementChild.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    } else {
      // 顶层评论：新建一块，追加到列表末尾
      const item = document.createElement("div");
      item.className = "cm-item";

      const head = document.createElement("p");
      head.className = "cm-head";
      const user = document.createElement("span");
      user.className = "cm-user";
      user.textContent = meName;
      const time = document.createElement("span");
      time.className = "cm-time";
      time.textContent = stamp();
      head.append(user, time);

      const body = document.createElement("p");
      body.className = "cm-body";
      body.textContent = content;

      const replies = document.createElement("div");
      replies.className = "cm-replies";

      item.append(head, body, replies);
      cmList.appendChild(item);
      cmCount.textContent = Number(cmCount.textContent || 0) + 1;
      item.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    cmInput.value = "";
    cmParent.value = "";
    cmReplyTip.hidden = true;
    cmInput.placeholder = "说点什么…";
  } catch (err) {
    cmMsg.textContent = "网络出问题了";
  } finally {
    cmSend.disabled = false;
    cmInput.focus();
  }
};

