document.getElementById("submit").onclick= async () =>{
      const res =await fetch("/post/new/add",{
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify({
                "title": document.getElementById("title").value,
                "content": document.getElementById("content").value,
                "img_name": document.getElementById("imagePath").value
            })
      })
      data=await res.json()
      if (data.result){
           location.href="/"
      }else{
           document.getElementById("msg").textContent = data.msg
      }

}

document.getElementById("file").onchange = async () =>{
       const input = document.getElementById("file");
       const file = input.files[0];
       const fd = new FormData();
       document.getElementById("preview").hidden = false;
       document.getElementById("previewImg").src = URL.createObjectURL(file);
       document.getElementById("fileName").textContent = file.name;
       fd.append("img",file);

       const res = await fetch("/upload",{
           "method": "POST",
           "body": fd,
       });
       const json = await res.json();
       if (json.result) {
            document.getElementById("imagePath").value = json.data;
       } else {
            document.getElementById("msg").textContent = json.msg;
       }
      
}
