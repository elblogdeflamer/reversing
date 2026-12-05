---
layout: post
title: "Crear una simple calculadora en javascript y html"
date: 2025-03-03
---

<p>Hola amigos hoy les dejare un codigo de una calculadora muy simple no es la gran cosa pero es para entretenerse un rato, lo hice lo mas simple que pude y sencillo solo copean el codigo y lo pegan en el bloc de notas y le ponen la extencion html&nbsp;</p><p>bueno aqui una imagen de ella</p><p><br /></p><div class="separator" style="clear: both; text-align: center;"><img border="0" data-original-height="468" data-original-width="556" height="269" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjWTU3MlYlb1C270L9o1AtTi_ym2C_aK3OmGal-Ag4bamIA9LzcJoAEoUWfLfnkWYP5EhFg3Pljxt7D2kv-zHyBzs_YT_5LzOHJnCLBopX8UfGcNzW-Ku47bfhCnUvZnhVNmipCxSwsHw0JpCMKeAuBknt6CLrBGFxrCAa2yhqzFmsyQp-rNAYJrWYXTAk/s320/fff.png" width="320" /></div>bueno aqui el codigo&nbsp;<div><br />&nbsp;

<div style="background-color: #333333; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Calculadora&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee&gt;Mi Calculadora&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;input type="text" value="" size="30" id="log" disabled&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="1" onclick="num('1')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="2" onclick="num('2')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="3" onclick="num('3')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="+" onclick="num('+')" style="width:50;height:50;font-size:30;"&gt;&lt;br&gt;

&lt;input type="button" value="4" onclick="num('4')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="5" onclick="num('5')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="6" onclick="num('6')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="-" onclick="num('-')" style="width:50;height:50;font-size:30;"&gt;&lt;br&gt;

&lt;input type="button" value="7" onclick="num('7')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="8" onclick="num('8')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="9" onclick="num('9')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="*" onclick="num('*')" style="width:50;height:50;font-size:30;"&gt;&lt;br&gt;

&lt;input type="button" value="AC" onclick="num('ac')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="0" onclick="num('0')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="=" onclick="num('=')" style="width:50;height:50;font-size:30;"&gt;
&lt;input type="button" value="/" onclick="num('/')" style="width:50;height:50;font-size:30;"&gt;&lt;br&gt;

&lt;/center&gt;
&lt;script&gt;
function num(n)
{
  switch (n)
  {
     case "1":
	 case "2":
	 case "3":
	 case "4":
	 case "5":
	 case "6":
	 case "7":
	 case "8":
	 case "9":
	 case "0":
	 case "+":
	 case "-":
	 case "*":
	 case "/":
        document.getElementById("log").value+=n
		break
	 case "ac":
	    document.getElementById("log").value=""
		break
	 case "=":
	    var cadena=document.getElementById("log").value
	    document.getElementById("log").value=eval(cadena)
        break
  }
}  

&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>



<br /><p>como ven primero declaramos los input que son el cuadro de texto y los botones y mas abajo en el bloque script se encuentra la funcion <span style="color: #2b00fe;">num(n)&nbsp;</span>la cual obtiene el elemento que fue precionado si es un numero o un operando mas, menos, multiplicacion y&nbsp;etcétera.</p><p>si preciona el boton AC limpia el cuadro de texto y si preciona el igual calcula la ecuacion con el comando eval</p><p>espero les guste y si hago cosas sencillas es que son para principiantes que van empesando en el mundo de la programacion, yo no me declaro maestro o profecional soy novato a un y me toca mucho que aprender saludos Flamer</p><p><br /></p></div>