---
layout: page
title: "Reto 1"
permalink: /reto-1/
---

<div><span style="color: #2b00fe; font-size: large;">Este reto es sencillo si no lo resuelves eres un lammber</span></div><div><br /></div><div><br /></div><div><br /></div><div><br />

<center><span style="color: red; font-size: large;">  
Contraseña:</span><input id="pass" style="background-color: #f4f4f4; border-radius: 8px; border: 2px solid rgb(204, 204, 204); padding: 15px; width: 300px;" type="text" /><br /><br />
<input onclick="verifica()" type="button" value="Seguir" />  
</center>
<script>
function verifica()
  {
      let pass = document.getElementById("pass").value;
      let suma = 0;

    for(let i = 0; i < pass.length; i++)
    {
        suma += pass.charCodeAt(i);
    }

    if(suma == 3560)
    {
        alert("Felicidades La Clave Es Correcta, Pasa al Siguiente Nivel");
        window.location.href="https://elblogdeflamer.github.io/reversing/reto-2a.html";
    }
   
    if(suma==2221)
    {
        alert("Felicidades La Clave Es Correcta, Pasa al Siguiente Nivel");
        window.location.href="https://elblogdeflamer.github.io/reversing/reto-2b.html"; 
    }
    
}
</script>  





</div><div><br /></div><div><br /></div><div><br /></div>&nbsp;
