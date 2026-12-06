let mode = "login";
const title = document.querySelector("h1");
const btn   = document.getElementById("loginbt");
const reg   = document.getElementById("toRegister");   
reg.onclick = () => {
    mode = mode === "login" ? "register" : "login";
    title.textContent = mode === "login" ? "登录" : "注册";
    btn.textContent   = mode === "login" ? "登录" : "注册";
    reg.textContent   = mode === "login" ? "注册" : "去登录";
};
document.getElementById("loginbt").onclick = async () => {
    const url = mode === "login" ? "/userLogin" : "/userSign";
    const res = await fetch(url,{
              method: "POST",
              headers: {"Content-Type": "application/json"},
              body: JSON.stringify({
                      username: document.getElementById("username").value,
                      password: document.getElementById("password").value
              }),
    })
    const data=await res.json();
    if(data.result){
        location.href="/"
    }
    else{
        document.getElementById("msg").textContent= mode==="login"?"用户名或者密码错误":"用户名已存在";
    }
}


