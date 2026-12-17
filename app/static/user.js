let mode = "login";
const title = document.querySelector("h1");
const btn   = document.getElementById("loginbt");
const reg   = document.getElementById("toRegister");
const msg   = document.getElementById("msg");

function switchMode(m) {
    mode = m;
    title.textContent = mode === "login" ? "登录" : "注册";
    btn.textContent   = mode === "login" ? "登录" : "注册";
    reg.textContent   = mode === "login" ? "注册" : "去登录";
}

reg.onclick = () => {
    msg.textContent = "";
    msg.classList.remove("ok");
    switchMode(mode === "login" ? "register" : "login");
};

document.getElementById("loginbt").onclick = async () => {
    msg.textContent = "";
    msg.classList.remove("ok");

    const url = mode === "login" ? "/userLogin" : "/userSign";
    const res = await fetch(url, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            username: document.getElementById("username").value,
            password: document.getElementById("password").value
        }),
    })
    const data = await res.json();

    if (!data.result) {
        msg.textContent = data.msg;
        return;
    }

    if (mode === "login") {
        location.href = "/";
    } else {
        // 注册成功：留在原页，提示后切回登录
        document.getElementById("password").value = "";
        switchMode("login");
        msg.textContent = "注册成功，请用刚才的账号登录";
        msg.classList.add("ok");
        document.getElementById("username").focus();
    }
}


