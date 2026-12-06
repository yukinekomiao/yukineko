
document.getElementById("submit").onclick= async () =>{
      const res =await fetch("/post/new/add",{
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify({
                "title": document.getElementById("title").value,
                "content": document.getElementById("content").value
            })
      })
      data=await res.json()
      if (data.result){
           location.href="/"
      }else{
           document.getElementById("msg").textContent = data.msg
      }

}