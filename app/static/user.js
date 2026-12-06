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
    if (!data.result){
        document.getElementById("msg").textContent = data.msg
        return;
    }
    if(mode==="login"){
        // 转主页
        location.href="/"
    }else{
        //转登录
        location.href="/login";
    }
}


