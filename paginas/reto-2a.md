---
layout: page
title: "Reto 2.A"
permalink: /reto-2a/
---

<p><span style="font-size: large;"><span style="color: #ffa400;">Hola si llegastes hasta aqui eres bueno pero de aqui en adelante no sera facil, suerte</span>&nbsp;</span></p><p><br /></p><center><span style="color: red; font-size: large;">
Contraseña:</span><input id="pass" style="background-color: #f4f4f4; border-radius: 8px; border: 2px solid rgb(204, 204, 204); padding: 15px; width: 300px;" type="text" /><br /><br />
<input onclick="very()" type="button" value="Verificar" />
<script>
function very()
  {
      let pass = document.getElementById("pass").value;
	  let digi,res="";
	
    for(let i = 0; i < pass.length; i++)
    {
        digi= pass.charCodeAt(i)-7;
		res+=String.fromCharCode(digi);
    }
    window.location.href="https://elblogdeflamer.github.io/reversing/" + res; 
  }
</script> 
</center>


<p></p><p><br /></p><p><br /></p><p><br /></p>
