---
layout: page
title: "Reto 2.A.1"
permalink: /reto-2a1/
---

<div style="text-align: center;"><span style="color: #6aa84f; font-size: large;">Guau me sorprende tu astucia pero hasta aquí llegastes amigo mio</span></div><div><br />

<center><span style="color: red; font-size: large;">  
Contraseña:</span><input id="pass" style="background-color: #f4f4f4; border-radius: 8px; border: 2px solid rgb(204, 204, 204); padding: 15px; width: 300px;" type="text" /><br /><br />
<input onclick="very()" type="button" value="verificar" />
</center>  

</div><div><br />
<script>
function very()
  {
    let f = new Date();
    let d = f.getDate();
    let pass = document.getElementById("pass").value;
    let x, digi, s = 0, u = "";

    for (x = 0; x < pass.length; x++)
    {
      digi = pass[x].charCodeAt(0); 
      s = digi ^ d;             
      s = s << 2;                   
      digi = s.toString();  
      digi=digi.substr(0, 2);
      u+= String.fromCharCode(digi); 
    }
    
    digi=u[1];
    s=digi.charCodeAt(0);
    s+=17;
    u=u[0] + (String.fromCharCode(s)).toLowerCase() + u[2]; 
    window.location.href="https://elblogdeflamer.blogspot.com/p/reto-"+ u + ".html";
  }


</script>
</div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div>