---
layout: post
title: "Generador de claves del reto 2 de Rogerfm"
date: 2025-05-23
---

<p>Hola amigos aqui les traigo el generador de claves para el reto 2 de la pagina rogerfm, no puedo explicar como funciona en modo ensamblador pero les dejo el generador en html y javascript, asi se daran una idea de como funciona para generar la clave para cada nombre, aqui una foto del programa</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3GYHDaikmemrMncrjPxxIAhasiDU6IKoVkGioJUc97p5sU2LGIYtwK5_2dV8OcAdlqOCDEW_WlVkxYDF6Amk_lv9LqgWH8YaFXswW3WLc0JjgZxh0f5niL1C6TWk_4yIg07LLMjQ3uxR-Ux3ti8UciQb50KIGi8FQcGf4Xajo27ymiuMpVtWIFQ16Iwo/s514/gg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="206" data-original-width="514" height="160" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3GYHDaikmemrMncrjPxxIAhasiDU6IKoVkGioJUc97p5sU2LGIYtwK5_2dV8OcAdlqOCDEW_WlVkxYDF6Amk_lv9LqgWH8YaFXswW3WLc0JjgZxh0f5niL1C6TWk_4yIg07LLMjQ3uxR-Ux3ti8UciQb50KIGi8FQcGf4Xajo27ymiuMpVtWIFQ16Iwo/w400-h160/gg.png" width="400" /></a></div><br /><p><br /></p><p>y por haca una foto del generador de claves</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTvFU6K9XfPW_X3VNPTSQAWOcvYawncRVro5JEhi1FnnADY27tNR__4gTop72f0lAepOg1f4n5O2P4GDaIJs0I5YqYvNI0iA_IyEV8qjd-RkezOHvo2JWhD4ClhqOWKbMcHWLB4OE-U7gc4Auf_4HYJiks4GjtOxwvtQrBApXp9OicS-eJGORmA7XzAU8/s905/gg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="253" data-original-width="905" height="178" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTvFU6K9XfPW_X3VNPTSQAWOcvYawncRVro5JEhi1FnnADY27tNR__4gTop72f0lAepOg1f4n5O2P4GDaIJs0I5YqYvNI0iA_IyEV8qjd-RkezOHvo2JWhD4ClhqOWKbMcHWLB4OE-U7gc4Auf_4HYJiks4GjtOxwvtQrBApXp9OicS-eJGORmA7XzAU8/w640-h178/gg.png" width="640" /></a></div>bueno el codigo es el siguiente, lo hise sencillo&nbsp;<div><br /></div><div>
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Keygen Crackme 2 Rogerfm&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee&gt;Keygen Crackme 2 rogerfm   ...:::Flamer:::...&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Nombre:&lt;input type="text" id="nom" size="40" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
Serial:&amp;nbsp;&amp;nbsp;&amp;nbsp;&amp;nbsp;&lt;input type="text" id="pass" size="40" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Generar" onclick="generar(0)"&gt;
&lt;input type="button" value="Limpiar" onclick="limpiar()"&gt;
&lt;/center&gt;
&lt;script&gt;

function generar(y)
{
   let x,digito,d,edi=0,nick=document.getElementById("nom").value
   
   
   if(nick.length&gt;=4 &amp;&amp; nick.length&lt;=10)
   {
      d2=45
      digito=nick.substring(x-1,x)
      d=digito.charCodeAt(0) * d2
      edi=d 
      d2++
	  
      for(x=2;x&lt;=nick.length;x++)
      {
         digito=nick.substring(x-1,x)
		 d=digito.charCodeAt(0) * d2
		 edi+=d
         d2++		 
      }
	  document.getElementById("pass").value=edi
   }
   else
   {
      alert("El nombre debe contener 4 a 10 digitos")	  
   }
   
   
}

function limpiar()
{
   document.getElementById("nom").value=""
   document.getElementById("pass").value=""
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  
  
  
  
  <br /><p>asi que solo copean y pegan en el bloc de notas y lo renombran como reto.html&nbsp;</p><p>bueno saludos y espero les guste Flamer</p><p><br /></p></div>