---
layout: post
title: "Solucion Del Reto Primer Crackme De Alfa"
date: 2026-04-27
---

<p>Hola amigos hoy veremos un mini tutorial de como resolver el primer crackme de alfa, ya resolví anteriormente un reto de el, era un keygenme y deje el generador de claves aquí el tema</p><p><a href="https://elblogdeflamer.blogspot.com/2025/08/generador-de-claves-del-reto-1-de-alfa.html">https://elblogdeflamer.blogspot.com/2025/08/generador-de-claves-del-reto-1-de-alfa.html</a>&nbsp;</p><p>bueno este es una foto de el reto que veremos hoy</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxxLAds2w-b-Xe7ydiTELr26eMAUv7gz38a1atsQsSYwL6gSMCW3XzQK3ANEGnFlQjMFmkwL53ziUIaw285GdDIGFUpv8Hax2NnGC-pBQ1Dy42r58ELC1D8hddWdqm5HUCrXyjUJjiAkpKQB0ubf3rD0o_FqDWdHoHxyXuUWb80a3OzzAPrwFOKw6cR2M/s993/Captura%20de%20pantalla%202026-04-27%20152652.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="585" data-original-width="993" height="189" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxxLAds2w-b-Xe7ydiTELr26eMAUv7gz38a1atsQsSYwL6gSMCW3XzQK3ANEGnFlQjMFmkwL53ziUIaw285GdDIGFUpv8Hax2NnGC-pBQ1Dy42r58ELC1D8hddWdqm5HUCrXyjUJjiAkpKQB0ubf3rD0o_FqDWdHoHxyXuUWb80a3OzzAPrwFOKw6cR2M/s320/Captura%20de%20pantalla%202026-04-27%20152652.png" width="320" /></a></div><br /><p>Como vemos en la imagen nos pide nombre y serial, yo al principio creía que el serial se creaba según el nombre u otro método, creí que era variable, pero no es asi, ya que es constante y el nombre puede ser cual sea ya verán de que hablo</p><p>para no hacer una explicación larga y no puedo poner cosas de ensamblador les dejaré en JavaScript lo que hace el código bueno ingresamos como serial 999 y el reto hace esto</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Reto Alfa&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
Serial&lt;input type="number" value="0" id="pass"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Validar" onclick="verifica()"&gt;
&lt;/center&gt;
&lt;script&gt;
function verifica()
{
   let res,serial;

   serial=document.getElementById("pass").value;

   res=serial + 4294966796;//0xFFFFFE0C;
   res=res + res + res;

   if(res==123456)
   {
      alert("Muy Bien Felicidades Clave Correcta");
   }	
   else
   {
      alert("Error Clave Incorrecta");
   }	
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>
  


<p></p><p>&nbsp;</p><p>La parte donde le suma 4294966796 yo lo puse en decimal, pero en lenguaje ensamblador es FFFFFE0C, ya que es de 32 bits y no puede cargar más, al sumar nos da 999 nos da como resultado 1000001F3 y como el registro no puede representar ese valor nos arroja 000001F3.</p><p>Bueno espero que haya quedado claro el registro no puede representar más valor, ya que es de 32 bits así que los recorta y como ven ya les puse en JavaScript lo que hace el crackme, así que el resultado lo calculamos así</p><p>res=123456/3 es igual a 41152 que en hexadecimal es A0C0</p><p>ahora para que nos dé en la resta de FFFFFE0C ponemos 10000A0C0 y lo hacemos en la calculadora de Windows</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjcHwLSDF3syEFbV1UhSoH9EA67rTnscPuS9iKPy1SejRykFbpwzdYx6zsiNNwvBtNhbz7P_8Pmj0PVkDrsKgQZZ4CfOwMZRJzvor6c8mmB0kxktEcx6ItS2teQferwXeYvdbWLKvZoWhgH2nZkHFBHUsnsPTGMOWkhv-gb9Fztqu7tSgMt0-QKdic-JRo/s518/Captura%20de%20pantalla%202026-04-27%20161417.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="518" data-original-width="475" height="320" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjcHwLSDF3syEFbV1UhSoH9EA67rTnscPuS9iKPy1SejRykFbpwzdYx6zsiNNwvBtNhbz7P_8Pmj0PVkDrsKgQZZ4CfOwMZRJzvor6c8mmB0kxktEcx6ItS2teQferwXeYvdbWLKvZoWhgH2nZkHFBHUsnsPTGMOWkhv-gb9Fztqu7tSgMt0-QKdic-JRo/s320/Captura%20de%20pantalla%202026-04-27%20161417.png" width="293" /></a></div><br /><p>así que el serial correcto de este reto es 41652 y nos muestra lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgs9HHQqte3aVov2xI80gopz6fkggudHJvJ7FLZrxCb93iJuBeDH8LmypEUNwlGddMUAI4XXF-Dbo-v3z5kB1SlyEHnvb8vXuORkaCuXnk7DB1L60MOskx8HMOYgnnTcXLZoY00UK6IkjvBe52YxXnjo4Wx-zUfW-qsBxRtbdYrgM3t36xd3cT3vBMO-KE/s1091/Captura%20de%20pantalla%202026-04-27%20162351.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="400" data-original-width="1091" height="234" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgs9HHQqte3aVov2xI80gopz6fkggudHJvJ7FLZrxCb93iJuBeDH8LmypEUNwlGddMUAI4XXF-Dbo-v3z5kB1SlyEHnvb8vXuORkaCuXnk7DB1L60MOskx8HMOYgnnTcXLZoY00UK6IkjvBe52YxXnjo4Wx-zUfW-qsBxRtbdYrgM3t36xd3cT3vBMO-KE/w640-h234/Captura%20de%20pantalla%202026-04-27%20162351.png" width="640" /></a></div><p><br /></p><p>Nota aclaró si ejecutan el código anterior de html y JavaScript no resultara eso es solo una representación de lo que hace el reto y en ensamblador se representa diferente eso es solo una muestra de lo que hace, en fin saludos Flamer y espero les haya gustado</p><p><br /></p>