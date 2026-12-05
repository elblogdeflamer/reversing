---
layout: post
title: "Juego piedra, papel o tijeras en javascript y html"
date: 2025-04-28
---

<p>Hola amigos hoy les dejare un simple codigo en javascript y html, es el juego pidra, papel o tijeras...es muy simple ya que no le puse muchos elementos y no le puse quien va ganando ni puntuacion ni nada por el estilo...primero creamos los elementos que son los botones a usar en html asi</p><p><span style="color: #2b00fe;">&lt;html&gt;</span></p><p><span style="color: #2b00fe;">&lt;head&gt;&lt;title&gt;Juego Piedra, Papael o Tijera&lt;/title&gt;</span></p><p><span style="color: #2b00fe;">&lt;/head&gt;</span></p><p><span style="color: #2b00fe;">&lt;body&gt;</span></p><p><span style="color: #2b00fe;">&lt;marquee style="font-size:30;"&gt;Juego Piedra, Papael o Tijera ...::::By Flamer::::...&lt;/marquee&gt;</span></p><p><span style="color: #2b00fe;">&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;center&gt;</span></p><p><span style="color: #2b00fe;">&lt;input type="button" value="?"&nbsp; id="maquina" style="font-size:50;width:70;text-align:center;"&gt;&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;input type="button" value="🧻" id="op1" style="font-size:50;width:70;"&nbsp; onclick="stop('🧻')" disabled&gt;</span></p><p><span style="color: #2b00fe;">&lt;input type="button" value="✄" id="op2" style="font-size:50;width:70;"&nbsp; onclick="stop('✄')" disabled&gt;</span></p><p><span style="color: #2b00fe;">&lt;input type="button" value="🪨" id="op3" style="font-size:50;width:70;"&nbsp; onclick="stop('🪨')" disabled&gt;&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;div id="result" style="font-size:30;"&gt;Presiona Click Para Jugar &lt;/div&gt;&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;input type="button" id="boton" value="Jugar" style="font-size:30;width:100;" onclick="star()"&gt;</span></p><p>son los botones a usar y la marquesina, asi como el div bueno ahora pasamos al codigo en javascript y es la funcion star()</p><p><span style="color: #2b00fe;">let tid=0</span></p><p><span style="color: #2b00fe;">function star()</span></p><p><span style="color: #2b00fe;">{</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;let opcion=parseInt(Math.random()*(4-1)+1)</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op1").disabled=false</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op2").disabled=false</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op3").disabled=false</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("boton").disabled=true</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;switch(opcion)</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;{</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; case 1:</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; &nbsp;document.getElementById("maquina").value="🧻"</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; case 2:</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; &nbsp;document.getElementById("maquina").value="✄"</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; case 3:</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; &nbsp;document.getElementById("maquina").value="🪨"</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; default:</span></span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;alert("fuera de rango")</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;break <span style="white-space: pre;">		</span>&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;}</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;tid=setTimeout("star()",10)</span></p><p><span style="color: #2b00fe;">}</span></p><p>como ven declaramos la variable tid como global y despues dentro de la funcion star inicializamos la variable opcion en un numero al azar de 3 a 1....Nota le puse 4 por que asi me da numeros de 3 a 1 seguimos despues ponemos la opcion disabled a false a los botones op1,op2 y op3 y true al boton que es jugar, para despues preguntar en un switch si la variable opcion vale 1,2 o 3...dependiendo el valor que se le dio al azar se le asigna un valor papel, tijeras o piedra y se le asigna al boton llamado maquina...por ultimo tenemos el comando setTimeout que manda llamar la funcion star hasta que el usuario presione un boton y se detenga, esa opcion esta en la funcion stop que es la siguiente</p><p><span style="color: #2b00fe;">function stop(x)</span></p><p><span style="color: #2b00fe;">{</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;clearTimeout(tid)</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op1").disabled=true</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op2").disabled=true</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("op3").disabled=true</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;document.getElementById("boton").disabled=false</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;let y=document.getElementById("maquina").value</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;switch(x)</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;{</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; case "🪨":</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; &nbsp;if(y=="🪨")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Empate 🪨 Es Igual a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> else if(y=="🧻")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Perdistes 🪨 No Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> else</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Ganastes 🪨 Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; case "🧻":</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; &nbsp;if(y=="🧻")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Empate 🧻 Es Igual a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> else if(y=="✄")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Perdistes 🧻 No Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;else</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Ganastes 🧻 Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; case "✄":</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; if(y=="✄")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Empate ✄ Es Igual a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> else if(y=="🪨")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Perdistes ✄ No Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> else</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp; document.getElementById("result").innerHTML="Ganastes ✄ Le Gana a " + y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span> break</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; default:</span></span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;alert("fuera de rango")</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;break <span style="white-space: pre;">		</span>&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;}</span></p><p><span style="color: #2b00fe;">}&nbsp;</span></p><p>lo que hace esta funcion es detener el bucle con el comando&nbsp;clearTimeout y poner los botones op1,op2 y op3 en true y el boton en false y recive la opcion que fue seleccionada por el usuario y se almacena en x para despues asignarle el valor de maquina a "y" y luego con el comando switch preguntar dentro de el si ganastes, perdistes o empatastes</p><p>bueno aqui el codigo completo</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Juego Piedra, Papael o Tijera&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee style="font-size:30;"&gt;Juego Piedra, Papael o Tijera ...::::By Flamer::::...&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;input type="button" value="?"  id="maquina" style="font-size:50;width:70;text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="🧻" id="op1" style="font-size:50;width:70;"  onclick="stop('🧻')" disabled&gt;
&lt;input type="button" value="✄" id="op2" style="font-size:50;width:70;"  onclick="stop('✄')" disabled&gt;
&lt;input type="button" value="🪨" id="op3" style="font-size:50;width:70;"  onclick="stop('🪨')" disabled&gt;&lt;br&gt;&lt;br&gt;
&lt;div id="result" style="font-size:30;"&gt;Presiona Click Para Jugar &lt;/div&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="boton" value="Jugar" style="font-size:30;width:100;" onclick="star()"&gt;

&lt;script&gt;
let tid=0
function star()
{
   let opcion=parseInt(Math.random()*(4-1)+1)
   
   document.getElementById("op1").disabled=false
   document.getElementById("op2").disabled=false
   document.getElementById("op3").disabled=false
   
   document.getElementById("boton").disabled=true
   
   switch(opcion)
   {
      case 1:
	     document.getElementById("maquina").value="🧻"
		 break
	  case 2:
	     document.getElementById("maquina").value="✄"
		 break
	  case 3:
	     document.getElementById("maquina").value="🪨"
		 break
	  default:
         alert("fuera de rango")
         break 		 
   }
   tid=setTimeout("star()",10)
}
function stop(x)
{
   clearTimeout(tid)
   
   document.getElementById("op1").disabled=true
   document.getElementById("op2").disabled=true
   document.getElementById("op3").disabled=true
   
   document.getElementById("boton").disabled=false
   
   let y=document.getElementById("maquina").value
   switch(x)
   {
      case "🪨":
	     if(y=="🪨")
		 {
		    document.getElementById("result").innerHTML="Empate 🪨 Es Igual a " + y
		 }
		 else if(y=="🧻")
		 {
		    document.getElementById("result").innerHTML="Perdistes 🪨 No Le Gana a " + y
		 }
		 else
		 {
		    document.getElementById("result").innerHTML="Ganastes 🪨 Le Gana a " + y
		 }
		 break
	  case "🧻":
	     if(y=="🧻")
		 {
		    document.getElementById("result").innerHTML="Empate 🧻 Es Igual a " + y
		 }
		 else if(y=="✄")
		 {
		    document.getElementById("result").innerHTML="Perdistes 🧻 No Le Gana a " + y
		 }
         else
		 {
		    document.getElementById("result").innerHTML="Ganastes 🧻 Le Gana a " + y
		 }
		 break
	  case "✄":
	    if(y=="✄")
		 {
		    document.getElementById("result").innerHTML="Empate ✄ Es Igual a " + y
		 }
		 else if(y=="🪨")
		 {
		    document.getElementById("result").innerHTML="Perdistes ✄ No Le Gana a " + y
		 }
		 else
		 {
		    document.getElementById("result").innerHTML="Ganastes ✄ Le Gana a " + y
		 }
		 break
	  default:
         alert("fuera de rango")
         break 		 
   }
}
&lt;/script&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>






<p></p><p>bueno espero les sea de su agrado saludos Flamer y si hay algun error digan en los cometarios</p><p><br /></p>