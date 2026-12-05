---
layout: post
title: "Convertir De Texto a voz en JavaScript y Html"
date: 2026-03-03
---

Hola amigos hoy veremos como convertir de texto a voz en JavaScript, yo hace tiempo lo hice en VBScript, pero ahora lo traigo en JavaScript y HTML, les dejaré 2 códigos uno es con archivo .hta y el otro en HTML para que vean que se puede hacer de diferentes formas... bueno empezamos primero la versión hta es esta<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgbDzV-MnDnY35nrx_s_2-jMpnuwkkv3U7-Jzw6w34sOuk6LFOfbFAXpt4NGh-WdfX9ld3WYkEwRf9sdVRhMEaqMyzLcD2xOM6TdWOWAfEz-MXChOBT4E5mHyLPDs5Lu4pOpoITxM-_BxDsC0IGvAclVYt_8MjGPNGU-sL4lijYI9Q4IhUCtIecku9SjSQ/s745/Captura%20de%20pantalla%202026-03-03%20134224.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="529" data-original-width="745" height="284" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgbDzV-MnDnY35nrx_s_2-jMpnuwkkv3U7-Jzw6w34sOuk6LFOfbFAXpt4NGh-WdfX9ld3WYkEwRf9sdVRhMEaqMyzLcD2xOM6TdWOWAfEz-MXChOBT4E5mHyLPDs5Lu4pOpoITxM-_BxDsC0IGvAclVYt_8MjGPNGU-sL4lijYI9Q4IhUCtIecku9SjSQ/w400-h284/Captura%20de%20pantalla%202026-03-03%20134224.png" width="400" /></a></div><br /><div>su codigo es el siguiente</div><div><br /></div><div>


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;De texto a Voz&lt;/title&gt;
&lt;/head&gt;

&lt;body&gt;
&lt;marquee&gt;De texto a Voz By Flamer&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Texto:&lt;br&gt;&lt;br&gt;
&lt;textarea id="text" name="comentarios" rows="20" cols="50"&gt;Hola mundo&lt;/textarea&gt;&lt;br&gt;
&lt;input type="button" value="Aceptar" onclick="hablar()"&gt;
&lt;/center&gt;
&lt;script&gt;
function hablar()
{
   var voz = new ActiveXObject("SAPI.SpVoice"); //crea un objecto SAPI
   var txt = document.getElementById("text").value; //toma el valor del campo de texto text
   
   if(txt=="")
   {
      alert("Campo de voz vacio");
   }
   else
   {
      voz.Speak(txt); //reproduce el texto a voz
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>





</div><div><br /></div><div><span style="font-size: 16px;">lo copean y aguardan con el nombre</span>&nbsp;"<span style="color: #2b00fe;">voz.hta</span>" n<span style="font-size: 16px;">o olviden la extensión .hta y aprobar.</span></div><p style="font-size: 16px;">Ahora, si lo quieren hacer con la extensión HTML, aquí les dejo su código.</p><div><br /></div><div>

<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Texto a Voz JavaScript by Flamer&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h2&gt;Conversor de Texto a Voz&lt;/h2&gt;
&lt;textarea id="texto" rows="4" cols="30"&gt;Hola mundo, esto es una prueba de voz.&lt;/textarea&gt;
&lt;br&gt;
&lt;button onclick="hablar()"&gt;Hablar&lt;/button&gt;
&lt;/center&gt;
&lt;script&gt;
function hablar()
{
   // 1. Obtener el texto
   const texto = document.getElementById("texto").value;
            
   // 2. Crear el objeto de síntesis de voz
   const mensaje = new SpeechSynthesisUtterance(texto);
            
   // 3. Configurar idioma y voz
   mensaje.lang = 'es-ES'; // Idioma español
   mensaje.rate = 1; // Velocidad (0.1 a 10)
   mensaje.pitch = 1; // Tono (0 a 2)
            
   // 4. Reproducir
   window.speechSynthesis.speak(mensaje);
}
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>



</div><div><br /></div><div>lo copean y aguardan con el nombre "voz.html" y aqui una foto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7BGOrI6b0l4tf2qxVtfDMfKC4TYahXBHfVDHulwb8rTd3cFgJgRIOdan1Kenm-o8FszrO1oUecS9d-Nu5sDOQ5QyMnWadS3a_3E-nV4_j9Yj3G69PjSTdCS8DegmVoJ2nlB0ukiK8jqnOI3uEddpA933516oFM4dwpdBKhlh8liYICuHaj7HZc-rbsVQ/s396/Captura%20de%20pantalla%202026-03-03%20135008.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="235" data-original-width="396" height="238" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7BGOrI6b0l4tf2qxVtfDMfKC4TYahXBHfVDHulwb8rTd3cFgJgRIOdan1Kenm-o8FszrO1oUecS9d-Nu5sDOQ5QyMnWadS3a_3E-nV4_j9Yj3G69PjSTdCS8DegmVoJ2nlB0ukiK8jqnOI3uEddpA933516oFM4dwpdBKhlh8liYICuHaj7HZc-rbsVQ/w400-h238/Captura%20de%20pantalla%202026-03-03%20135008.png" width="400" /></a></div><div><br /></div>es algo simple pero entretenido y espero les guste saludos Flamer<div><br /></div><div><br /></div>