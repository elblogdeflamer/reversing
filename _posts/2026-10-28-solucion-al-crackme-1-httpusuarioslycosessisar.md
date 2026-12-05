---
layout: post
title: "Solucion Al Crackme 1 http://usuarios.lycos.es/sisar"
date: 2026-10-28
---

<p>Hola amigos hoy veremos la solución de un crackme sencillo, pero entretenido, no sé el nombre del usuario que lo creo solo sé que se publicó en http://usuarios.lycos.es/sisar</p><p>Aquí una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinoTqXDhpXHGDBhVfVqlV6c1iSkQfxGtasNJAOkjE1FFjNJgYmHwEkT5iJXIaL6PNlGduG0tAC078itHuqruaxIf2RjWjEAgkCN3_VkBjjohfQhwhMXFazl76qVgHSOP0gnwawsjvPp8rDGeArQH0trDG8Utcug18ki3NcxiQLX7Vcw_FmaMEvBm2Fb6U/s327/Captura%20de%20pantalla%202026-10-28%20132256.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="239" data-original-width="327" height="234" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinoTqXDhpXHGDBhVfVqlV6c1iSkQfxGtasNJAOkjE1FFjNJgYmHwEkT5iJXIaL6PNlGduG0tAC078itHuqruaxIf2RjWjEAgkCN3_VkBjjohfQhwhMXFazl76qVgHSOP0gnwawsjvPp8rDGeArQH0trDG8Utcug18ki3NcxiQLX7Vcw_FmaMEvBm2Fb6U/s320/Captura%20de%20pantalla%202026-10-28%20132256.png" width="320" /></a></div><br /><p>Así que lo abrimos con el depurador x32dbg y buscamos en los string y encontramos esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7ikTvjfFgYn9xPMYcHVO0b1vMxHSlbzsKtfauxF4ZfpSeMSkZ9X6s7bEe03k9ND3ryA-S_7lHED7zfBTMSQXuDfPSIFQWISs5Dkn5yKZ6sL1QKdArfuZP6ouoBf5o7yTs3vFgTqIfKHnGOA3IUUYit674f-yHcSCIJRJCP0CpDIo_-UxOHD_hHCRtiJw/s776/Captura%20de%20pantalla%202026-10-28%20132414.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="183" data-original-width="776" height="94" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7ikTvjfFgYn9xPMYcHVO0b1vMxHSlbzsKtfauxF4ZfpSeMSkZ9X6s7bEe03k9ND3ryA-S_7lHED7zfBTMSQXuDfPSIFQWISs5Dkn5yKZ6sL1QKdArfuZP6ouoBf5o7yTs3vFgTqIfKHnGOA3IUUYit674f-yHcSCIJRJCP0CpDIo_-UxOHD_hHCRtiJw/w400-h94/Captura%20de%20pantalla%202026-10-28%20132414.png" width="400" /></a></div><div><br /></div>Y nos manda a esta zona<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKUDrq7cf9oagrqJxK3Nel_uooSiqNenMV3Jw0EAZ7WOcq1N_lf5K6NTjOrx7pW_GSxLj60XCVBhiFPT0elyA1cIGi4J80jAkQda4tmWujXhVEYv8sXqgXlnLQFlbdPKcHIYR7gTftLgRKf0jCf0RNo5-Dp1xv8Z0Ex0N_vZpMb5-PnF7nMs1qqkveHos/s1300/Captura%20de%20pantalla%202026-10-28%20132553.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="712" data-original-width="1300" height="219" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKUDrq7cf9oagrqJxK3Nel_uooSiqNenMV3Jw0EAZ7WOcq1N_lf5K6NTjOrx7pW_GSxLj60XCVBhiFPT0elyA1cIGi4J80jAkQda4tmWujXhVEYv8sXqgXlnLQFlbdPKcHIYR7gTftLgRKf0jCf0RNo5-Dp1xv8Z0Ex0N_vZpMb5-PnF7nMs1qqkveHos/w400-h219/Captura%20de%20pantalla%202026-10-28%20132553.png" width="400" /></a></div><br /><div>Hay podemos ver el mensaje correcto y más arriba una API que compara así que le ponemos un breakpoint y lo ejecutamos</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgP5RHvHCe8B8qA5As0yA-f-o4WD2G43hPqxyOWqxetz7EkDOevMpAx8C88IfwXCUSaIDxNFIFUh7Pddb9c6zo3NwZcD7peEzCG1CwLih_XRH-KdIYBNoFXLKsgb5jvKxMixmhMu00i1kUqlWDL3T5gC2jvJ57Cc_y4ylmYlIBZykugJR7gnLwNb9iKYcs/s317/Captura%20de%20pantalla%202026-10-28%20133106.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="233" data-original-width="317" height="233" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgP5RHvHCe8B8qA5As0yA-f-o4WD2G43hPqxyOWqxetz7EkDOevMpAx8C88IfwXCUSaIDxNFIFUh7Pddb9c6zo3NwZcD7peEzCG1CwLih_XRH-KdIYBNoFXLKsgb5jvKxMixmhMu00i1kUqlWDL3T5gC2jvJ57Cc_y4ylmYlIBZykugJR7gnLwNb9iKYcs/s1600/Captura%20de%20pantalla%202026-10-28%20133106.png" width="317" /></a></div><br /><div>Y como vemos nos pide nombre de usuario y serial yo le pondré como nombre "polon" y como serial "123456" y damos clic en comprobar</div><div><br /></div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhmLBnv483Cp7CJ7lkyepUkw8963XQVpKzJj5C0gyTqu9BquK-PuGea52ZddqdA92SowSlAZbU0lKCf2tuaUmPRPpte8Jj2Cvq5qCO-yAN1KMtS1OnFQ56XkLz9kE0WGsUzkOJjCGhC6qrnCSteRC7SrXCwo0mbTVLhp7SeLNITmOc-e3cp4S-IYTcm9pY/s1538/Captura%20de%20pantalla%202026-10-28%20132806.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="481" data-original-width="1538" height="125" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhmLBnv483Cp7CJ7lkyepUkw8963XQVpKzJj5C0gyTqu9BquK-PuGea52ZddqdA92SowSlAZbU0lKCf2tuaUmPRPpte8Jj2Cvq5qCO-yAN1KMtS1OnFQ56XkLz9kE0WGsUzkOJjCGhC6qrnCSteRC7SrXCwo0mbTVLhp7SeLNITmOc-e3cp4S-IYTcm9pY/w400-h125/Captura%20de%20pantalla%202026-10-28%20132806.png" width="400" /></a></div><br />Y como podemos ver hay se mira que compara el serial que ingresamos con este otro "<span style="color: red;">;=&gt;?@AC</span>" y si cambiamos de nombre y ponemos como serial "123456" sigue comparando con la misma cadena así que ponemos como nombre "flamer" y como serial"<span style="color: red;">;=&gt;?@AC</span>" y nos arroja el cartelito correcto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIvuB0zKewZ9rb5XBELdeXYslx7PT0auDWog9wdR9Cuwkmcv3caPiCwJVygIbFmOOqv4W08e5LEsP8nMV2mfMwkilDAEqJlQuhYVy5i3jVUZTmmiupHqlRLbTQCRUcRO2Z_VACI3dCyKc-NC-g_nFvta1okXZ4dgS9n2c-yINFFfgbsjp5zS51u02KBtU/s377/Captura%20de%20pantalla%202026-10-28%20133546.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="377" data-original-width="359" height="320" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIvuB0zKewZ9rb5XBELdeXYslx7PT0auDWog9wdR9Cuwkmcv3caPiCwJVygIbFmOOqv4W08e5LEsP8nMV2mfMwkilDAEqJlQuhYVy5i3jVUZTmmiupHqlRLbTQCRUcRO2Z_VACI3dCyKc-NC-g_nFvta1okXZ4dgS9n2c-yINFFfgbsjp5zS51u02KBtU/s320/Captura%20de%20pantalla%202026-10-28%20133546.png" width="305" /></a></div><br /><div>Al parecer no se le puede hacer keygen, ya que el serial es el mismo para todos los nombres, se podría decir que lo tenemos resuelto, pero se preguntaran de donde viene esa cadena pues lo buscaremos y es más arriba en la línea 004021EA vemos que está la API&nbsp;<span style="color: #2b00fe;">vbaLenBstr</span>&nbsp;que es la encargada de decirnos la longitud de una cadena</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfbGapDv67gO8f44zbki2vUvYDdJtXBlpODmW3v_TBLE3_9kWx9ecTe76NqygrBqFawNrLIhUwvPIRFfsq0On0mBuICvaICLdNy5-9TofL9ac9nx79azaZP301t9LH-yzPjmYMejVFgIpQD_StDLykHztZ3FsSSnPuTg8aAizhryJrGBJylewKpvWLkxo/s1711/Captura%20de%20pantalla%202026-10-28%20134123.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="732" data-original-width="1711" height="171" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfbGapDv67gO8f44zbki2vUvYDdJtXBlpODmW3v_TBLE3_9kWx9ecTe76NqygrBqFawNrLIhUwvPIRFfsq0On0mBuICvaICLdNy5-9TofL9ac9nx79azaZP301t9LH-yzPjmYMejVFgIpQD_StDLykHztZ3FsSSnPuTg8aAizhryJrGBJylewKpvWLkxo/w400-h171/Captura%20de%20pantalla%202026-10-28%20134123.png" width="400" /></a></div><br /><div>Y por debajo de la API&nbsp;<span style="color: #2b00fe;">vbaLenBstr </span>&nbsp;se encuentra un ciclo que toma digito por dígito de una cadena o número constante que es este "1345679" y toma cada dígito de esta cadena y lo convierte a su valor ASCII para después sumarle A que en decimal es 10 y para después lo convierte de nuevo a cadena y el resultado del ciclo es el serial "<span style="color: red;">;=&gt;?@AC</span>"....Aquí les dejo en JavaScript que es lo que hace el programa l</div><div><br /></div><div>
  
  
  
  
  
  <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 1 http://usuarios.lycos.es/sisar ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Crackme 1 http://usuarios.lycos.es/sisar ...:::Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()"&gt;
&lt;/center&gt;
&lt;script&gt;
function copiar() 
{
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{ 
   let p="1345679",pass="";
   let x,digi;
   for(x=0;x&lt;p.length;x++)
   {
      digi=p[x].charCodeAt(0);
      digi=digi+10;
      pass+=String.fromCharCode(digi);
   }
   
   document.getElementById("pass").value=pass;  
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>

  
  
  
  
  
  
  
  
  
  
  
  </div><div><br /></div><div>Aquí una foto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjuLxeyE2kL446IIKRcYJCfR5ep8QVrMrvXyz7sTcxdGOITm-LyJmR9cgVeB0KVz0EzCSPEGWS4OxxejmCUfV2QSGF7kI5O_jArX2NusaGZNxW5NuR73BNLkDgwOL7j1mSe-zFqAgeHaX7eMOLPWssqtF0rD65uZEIFd6MjstUfuu7l-GVpEZpvQcO79n4/s1174/Captura%20de%20pantalla%202026-10-28%20135153.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="187" data-original-width="1174" height="64" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjuLxeyE2kL446IIKRcYJCfR5ep8QVrMrvXyz7sTcxdGOITm-LyJmR9cgVeB0KVz0EzCSPEGWS4OxxejmCUfV2QSGF7kI5O_jArX2NusaGZNxW5NuR73BNLkDgwOL7j1mSe-zFqAgeHaX7eMOLPWssqtF0rD65uZEIFd6MjstUfuu7l-GVpEZpvQcO79n4/w400-h64/Captura%20de%20pantalla%202026-10-28%20135153.png" width="400" /></a></div><br /><div><br /></div><div>Bueno amigos creo que eso es todo saludos Flamer y espero les haya gustado</div><div><br /></div>