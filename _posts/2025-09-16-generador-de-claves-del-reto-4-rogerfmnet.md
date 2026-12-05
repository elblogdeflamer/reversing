---
layout: post
title: "Generador De Claves Del Reto 4 Rogerfm.Net"
date: 2025-09-16
---

<p>Hola amigos hoy les traigo el reto 4 de la pagina rogerfm es un reto sencillo hace tiempo lo resolvi como en el 2019 si no me equivoco, bueno aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5KVvD8Qvq8dsI8btXxG0jxlyxNLpFbKfnbSh1IAX6UbrIJ09_pbIE5R23tT4nQtCJNBWatSCbs64moSlSCoIXJV8RbOauC-OdxMUrGKQyA2vLGlhOsQlGPRXEvlBBGOU4O1_pLytenV7vfoFwYiIQSNubvAvTQc__wFD6WxonmpiZNSQ9DFcVGJUQwXY/s335/hh.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="167" data-original-width="335" height="160" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5KVvD8Qvq8dsI8btXxG0jxlyxNLpFbKfnbSh1IAX6UbrIJ09_pbIE5R23tT4nQtCJNBWatSCbs64moSlSCoIXJV8RbOauC-OdxMUrGKQyA2vLGlhOsQlGPRXEvlBBGOU4O1_pLytenV7vfoFwYiIQSNubvAvTQc__wFD6WxonmpiZNSQ9DFcVGJUQwXY/s320/hh.png" width="320" /></a></div><br /><p>El serial solo acepta 8 digitos de longitud, si ingresamos otra cantidad de digitos marcara error y nos llebara al cartelito de "best luck next time :D" que quiere decir "Mucha suerte la próxima vez" bueno les dejo una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEixUbX5V_YG_LI0F36BOdPzUFfb6zVGRvYuwLBepZx71RNuBUEvlTfFhZwNptQH7l9jCyhXwi86cVnvu0RG7EXzgysGAdCQfxigLN5iEvi4BJlraDpQUswlElgivEEOJfn1gJGvQHGEojVBrttrUNEU5-IMsdWOQ4cFowM53SgiocirHo3jghAjFR6nUoo/s383/hh.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="288" data-original-width="383" height="241" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEixUbX5V_YG_LI0F36BOdPzUFfb6zVGRvYuwLBepZx71RNuBUEvlTfFhZwNptQH7l9jCyhXwi86cVnvu0RG7EXzgysGAdCQfxigLN5iEvi4BJlraDpQUswlElgivEEOJfn1gJGvQHGEojVBrttrUNEU5-IMsdWOQ4cFowM53SgiocirHo3jghAjFR6nUoo/s320/hh.png" width="320" /></a></div><br /><p>bueno creo que les dejare el codigo de como generar el serial correcto o seriales correctos por que hay varios, el generador de claves esta en html y javascript aqui esta</p>


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme 4 Rogerfm.Net ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Crackme 4 Rogerfm.Net&lt;/h1&gt;
Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp &lt;input type="text" id="pass" size='50' style="text-align:center;"&gt;&lt;input type="button" value="Copy" onclick="copiar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="10" value="Generar" onclick="auto()"&gt;
&lt;input type="button" id="11" value="Limpiar" onclick="limpia()"&gt;
&lt;/center&gt;
&lt;script&gt;
let tiempo; //variable tiempo
function copiar() //funcion copiar
{
   let c=document.getElementById('pass'); //declara c como un objecto de referencia del campo de texto con id pass
   c.select(); //selecciona lo que esta en el campo de texto con id pass
   document.execCommand('copy'); //copea lo seleccionado 
}
function limpia() //funcion limpiar
{
   document.getElementById("pass").value=""; //limpia el campo de texto con id pass
}
function generar() //funcion que genera la clave
{   
 let digi=new Array(7); //declara el arreglo digi
 let x=0,serial="";
 digi[0] = Math.floor(Math.random() * (127 - 35 + 1)) + 35; //genera un numero aleatorio entre el rango 127 y 35
 digi[4] = digi[0] - 3; //le resta 3 al valor aleatorio generado arriba para despues pasarcelo a la posicion 4
 digi[2] = Math.floor(Math.random() * (127 - 32 + 1)) + 32; //genera un valor aleatorio entre los rangos 127 y 32
 digi[6] = digi[2]; //le pasa el de arriva ala posicion 6 

 digi[1] = Math.floor(Math.random() * (127 - 39 + 1)) + 39; //genera un numero aleatorio entre el rango 127 y 39
 digi[5] = digi[1] - 7; //le resta 7 al valor aleatorio generado arriva para despues pasarcelo a la posicion 5
 digi[3] = Math.floor(Math.random() * (127 - 32 + 1)) + 32;//genera un numero aleatorio entre el rango 127 y 32
 digi[7] = digi[3];//le pasa el de arriva ala posicion 7

 for(x=0;x&lt;=7;x++) //ciclo for para convertir todos los valores decimales a su valor ascii
 {
    serial+=String.fromCharCode(digi[x]); //aqui toma cada valor decimal del arreglo y lo convierte a texto o asu valor ascii y lo concatena a serial
 }
 
 document.getElementById("pass").value=serial; //le pasa el valor de serial a el campo de texto
 tiempo=setTimeout("generar()",10); //manda llamar a la funcion generar
}
function auto() //funcion auto
{
  let nom=document.getElementById("10").value; //le pasa el valor a la variable nom
  
  if(nom=="Generar") //pregunta si nom es igual a Generar y si es asi entra
  {
     document.getElementById("10").value="Detener"; //aqui si entra cambea el nombre al boton y le pone detener
     generar(); //manda llamar la funcion generar 
  }
  else
  {
     document.getElementById("10").value="Generar"; //cambea el nombre al boton 
     clearTimeout(tiempo); //detiene el ciclo de estar llamando a la funcion generar
  }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

</code></pre></div>










<p>les dejo el codigo para que lo prueben y analizen aqui una foto de el</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjl1BG8G6ylj0hvSwo42uNST2HsDH4IYYQu1JC2vo4ZtfeupyAcaEnkIXGG6lkjI0ymzkI9uSJksG9yC-WPIxLNfcRWK-27EBopHjtmXTlVPzFvsaqhj9stkEVkxLrAxytNhg7Mjo920XSqS_7OpODyovEm-IkKZUKgznlzrUQ-BIBPWu_JMnanBK5SOhw/s565/hh.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="163" data-original-width="565" height="115" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjl1BG8G6ylj0hvSwo42uNST2HsDH4IYYQu1JC2vo4ZtfeupyAcaEnkIXGG6lkjI0ymzkI9uSJksG9yC-WPIxLNfcRWK-27EBopHjtmXTlVPzFvsaqhj9stkEVkxLrAxytNhg7Mjo920XSqS_7OpODyovEm-IkKZUKgznlzrUQ-BIBPWu_JMnanBK5SOhw/w400-h115/hh.png" width="400" /></a></div>asi que probamos e ingresamos esa clave<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDtE6qm3LqlkeBnLfohHNldGgG75KLg8sCgo1-bF97W7oFbiDm0z4onQWhoEG6dTVQzcbLBYM5edyIS5xUpIdIZb1RVTwaYMi4x3Lv0fUIekM1uzxI5KWhzHrjz7MVl4uOOwZYFtbKvZq5LEFgIXFCTQkKiq2ar9CZqtdyJfWjK2AgiCKcQVKE6zNWuMo/s428/hh.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="308" data-original-width="428" height="288" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDtE6qm3LqlkeBnLfohHNldGgG75KLg8sCgo1-bF97W7oFbiDm0z4onQWhoEG6dTVQzcbLBYM5edyIS5xUpIdIZb1RVTwaYMi4x3Lv0fUIekM1uzxI5KWhzHrjz7MVl4uOOwZYFtbKvZq5LEFgIXFCTQkKiq2ar9CZqtdyJfWjK2AgiCKcQVKE6zNWuMo/w400-h288/hh.png" width="400" /></a></div><br /><div>y como ven nos manda el cartelito correcto bueno creo que eso es todo si quieren probar el codigo ya saben como siempre copeen y pegan en el bloc de notas con la extencion .html saludos Flamer<p><br /></p></div>