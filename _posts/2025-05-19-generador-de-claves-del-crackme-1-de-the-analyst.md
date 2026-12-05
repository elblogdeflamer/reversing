---
layout: post
title: "Generador De Claves Del Crackme 1 de tHE ANALYST"
date: 2025-05-19
---

<p>Hola amigos como no puedo explicar como resolver los crackmes aqui les dejo el keygen o la solucion mejor dicho para los que quieren&nbsp;observar como funciona el keygen o como el crackme genera la clave bueno aqui una foto del crackme con mi nombre y serial</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVlsEFcTs38b8XkAh5QDkZ2M6rqA5dd1zUt_5pQqugbI9mllAwvnkrpTuaHtn6t9Ql_xDxzyYtCmcKSdC2FXVGOJWJAJzOVymTnxSTp5i94d57tIokYfJLK-1gAe6qkU3-MXaZE_BobjoteDaFXp-R2bBSe7CFFF6C2eddt_pAYZTyR_YXzbRUbyzhIr0/s505/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="210" data-original-width="505" height="166" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVlsEFcTs38b8XkAh5QDkZ2M6rqA5dd1zUt_5pQqugbI9mllAwvnkrpTuaHtn6t9Ql_xDxzyYtCmcKSdC2FXVGOJWJAJzOVymTnxSTp5i94d57tIokYfJLK-1gAe6qkU3-MXaZE_BobjoteDaFXp-R2bBSe7CFFF6C2eddt_pAYZTyR_YXzbRUbyzhIr0/w400-h166/1.png" width="400" /></a></div><br /><p>el codigo del keygen sera en HTML y JavaScript aqui una foto del keygen</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiFA9kRuRBcJqU0rhhAHzuQjEVUumAnpN9yKezhSjpxg3rZ1QSKev0S8FExj_XyOm0pxU4jz2WiUkmGjselvyA5FCpHRth2HyDK4dSff-PY1or0b_NYrQEK9foFrRHSWteO75ulOw-SBXNA1qX70HWWWgNukrcc3pc71pnVSc2K0FzydTbWu_yUvZtWZUk/s1346/gg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="394" data-original-width="1346" height="118" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiFA9kRuRBcJqU0rhhAHzuQjEVUumAnpN9yKezhSjpxg3rZ1QSKev0S8FExj_XyOm0pxU4jz2WiUkmGjselvyA5FCpHRth2HyDK4dSff-PY1or0b_NYrQEK9foFrRHSWteO75ulOw-SBXNA1qX70HWWWgNukrcc3pc71pnVSc2K0FzydTbWu_yUvZtWZUk/w400-h118/gg.png" width="400" /></a></div><br /><p>ahora el codigo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;keygen crackme1 de tHE ANALYST ...::::By Flamer::::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="color:white;font-size:50;"&gt;keygen crackme1 de tHE ANALYST ...::::By Flamer::::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;div style="color:white;font-size:30;"&gt;
Nombre:&amp;nbsp;&amp;nbsp;&lt;input type="text" id="nom" style="background-color:black;color:white;text-align:center;width:400;height:30;"&gt;&lt;br&gt;

Password:&lt;input type="text" id="pass" style="background-color:black;color:white;text-align:center;width:400;height:30;""&gt;&lt;br&gt;&lt;br&gt;
&lt;/div&gt;

&lt;input type="button" value="Generar" onclick="star(0)" style="width:100;height:30;"&gt;
&lt;input type="button" value="Automatico" onclick="star(1)" style="width:100;height:30;"&gt;
&lt;input type="button" value="Detener" onclick="stop()" style="width:100;height:30;"&gt;
&lt;input type="button" value="Limpiar" onclick="clear1()" style="width:100;height:30;"&gt;

&lt;/center&gt;
&lt;script&gt;
let time=0

function star(y)
{
   let x,digito,d,ebx=0,serial="",cadena="",largo,digi,nick=""
   
   if(y==1)
   {
      cadena="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
	  largo=parseInt(Math.random()*(26-5)+5)
	  l=cadena.length - 1
	  
	  for(x=0;x&lt;largo;x++)
	  {
	     digi=parseInt(Math.random()*(l-0)+0)
		 nick+=cadena.substring(digi-1,digi)
	  }
	  document.getElementById("nom").value=nick
   }
   else
   {   
      nick=document.getElementById("nom").value
   }
   
   for(x=1;x&lt;=nick.length;x++)
   {
      digito=nick.substring(x-1,x)
	  d=digito.charCodeAt(0) ^ x 
	  ebx+=d
   }
   d=d*6
   ebx=(ebx*128)+d
   serial=ebx.toString(16)
   document.getElementById("pass").value=serial.toUpperCase()
   
   if(y==1)
   {
       time=setTimeout("star(1)",10)
   }
}
function stop()
{
   clearTimeout(time)
}
function clear1()
{
   document.getElementById("nom").value=""
   document.getElementById("pass").value=""
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>




<p></p><p><br /></p><p>Una cosa este crackme ya lo habia publicado en los foros elhacker.net y en&nbsp;underc0de pero con la novedad de que el boton limpiar ya lo solucione...bueno saludos flamer y espero les guste<br />&nbsp;</p><p><br /></p>