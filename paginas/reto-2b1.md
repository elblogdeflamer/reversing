---
layout: page
title: "Reto 2.B.1"
permalink: /reto-2b1/
---

<div style="text-align: center;"><span style="color: #6aa84f; font-size: large;">Este sitio se acaba de restaurar asi que no lo rampas por favor jajajaja</span></div><div><br />

<center><span style="color: red; font-size: large;">  
Contraseña:</span><input id="pass" style="background-color: #f4f4f4; border-radius: 8px; border: 2px solid rgb(204, 204, 204); padding: 15px; width: 300px;" type="text" /><br /><br />
<input onclick="very()" type="button" value="verificar" />
</center>  

</div><div><br />
<script>
function very()
{
    let pass = document.getElementById("pass").value;
    let x, digi,suma1=0,suma2=1,op=0;

    for (x = 0; x < pass.length; x++)
    {
      digi=pass[x].charCodeAt(0) - 32;
      suma1+=digi;
	  
      if(op==0)
      {
	  digi=digi/100;
	  suma2=suma2*digi;
	  op++;
      }
      else
      {
          suma2=suma2*digi;
	  op=0;
      }
   }
   
   if(suma1==500 && suma2==120000)
   {
        alert("Espero hayas encontrado una clave ya que copear el link es de lammber");
        window.location.href="https://elblogdeflamer.github.io/reversing/reto-2b2";
   }  
}
    
    
   // 



</script>
</div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div><div><br /></div>
