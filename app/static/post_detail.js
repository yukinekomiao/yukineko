document.getElementById("btn").onclick = async () =>{
       const post_id = document.getElementById("btn").dataset.id;
       const res = await fetch(`/post/${post_id}/summay`);
       const data = await res.json();
       if(data.result){
         document.getElementById("sumBox").textContent = data.data;
       }
}

