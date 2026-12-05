---
layout: post
title: "Solucion al Crackme 7 de la pagina Rogerfm.Net"
date: 2026-06-26
---

<p>Hola amigos hoy veremos la solución del reto 7 de la página rogerfm.net, este reto hace tiempo lo había resuelto y ahora lo traigo de nuevo.</p><p>aquí una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjF99GMRxD0h17fxRz4d4viOEBGXZczj3hta3fDD31tR4VGZZlAJ6S20VSnYFiwZZVdyWfwlq9vmpU5MlIJ2F6YdAsGpg4zK8CPNh-wJpLc1ZYsuiLgRjHjt0r3CzqR2DhqPZe83glRQS_iNRohBvpje2B0SZF1W8jrd9dIcEIJ6wnQOvMP293NeNPBxC4/s330/Captura%20de%20pantalla%202026-06-26%20140135.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="154" data-original-width="330" height="149" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjF99GMRxD0h17fxRz4d4viOEBGXZczj3hta3fDD31tR4VGZZlAJ6S20VSnYFiwZZVdyWfwlq9vmpU5MlIJ2F6YdAsGpg4zK8CPNh-wJpLc1ZYsuiLgRjHjt0r3CzqR2DhqPZe83glRQS_iNRohBvpje2B0SZF1W8jrd9dIcEIJ6wnQOvMP293NeNPBxC4/s320/Captura%20de%20pantalla%202026-06-26%20140135.png" width="320" /></a></div><br /><p><br /></p><p>Este reto primeramente lee un valor desde el registro, si estas en una máquina de 32 bits el valor de registro será este</p><p><span style="color: #2b00fe;">HKEY_LOCAL_MACHINE\SOFTWARE\A Challenge for Newbies</span></p><p>y dentro de este la clave <span style="color: red;">REG_SZ </span>llamado <span style="color: red;">password</span>&nbsp; &nbsp;tenemos que encontrar el valor de esa clave&nbsp;</p><p>y si estás usando una máquina de 64bits la ruta es</p><p><span style="color: #2b00fe;">HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\A Challenge for Newbies&nbsp;</span></p><p>Con los mismos valores... Bueno la clave a encontrar y que se guarda en el registro en la ruta mencionada anteriormente es de 8 dígitos y se divide en partes.</p><p>La primera es que se suma cada dígito por su valor ASCII y el resultado lo multiplica por su posición y el resultado tiene que ser igual a 4684666</p><p><span style="color: red;">Nota: estamos en JavaScript, y este lenguaje lees desde la posición 0 o sea el dígito 0.... Pero en vez de empezar desde el dígito 0 empezaremos desde el dígito 1 o posición 1...</span></p><p>después toma los dígitos&nbsp; 5 y 4 y resta digito 5 - dígitos - 1</p><p>después toma los dígitos&nbsp; 4 y 2 y resta digito 4 - digito 2 - 1</p><p>después toma los dígitos&nbsp; 2 y 1 y resta digito 2 - digito 1 - 2</p><p>después toma los dígitos&nbsp; 1 y 6 y resta digito 1 - digito 6 - 7</p><p>después toma los dígitos&nbsp; 6 y 7 y resta digito 6 - digito 7 - 2</p><p>después toma los dígitos&nbsp; 7 y 8 y resta digito 7 - digito 8 - 2</p><p>después toma los digitos&nbsp; 8 y 3 y resta digito 8 - digito 3 - 0</p><p>como pueden ver es por fuerza bruta como el anterior así que yo hice un fuerza bruta, pero ami manera y es calando dígito por dígito y nos va diciendo que tan lejos o que tan cerca andamos y nos muestra el valor ASCII de cada dígito y la resta aquí se los dejo.... Nota: a ver si le entienden o yo solo me entiendo y me da pereza explicarlo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;head&gt;&lt;title&gt;Brute Force&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Solo Letras de (e) Hasta (t)&lt;br&gt;&lt;br&gt;
&lt;input type="text" id="clave" maxlength="8" style="width:150;height:40;font-size:25;text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Manual" onclick="calcular()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;div id="eti1" style="background:#FA0404;width:500;"&gt;Valor a encontrar es 4684666 ----&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti2" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti3" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti4" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti5" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti6" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti7" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;div id="eti8" style="background:#FA0404;width:500;"&gt;&lt;/div&gt;&lt;br&gt;
&lt;/center&gt;
&lt;script&gt;
function calcular()
{
   let pass,x,d1,d2,s,sum=0;

   pass=document.getElementById("clave").value;
   
   if(pass.length==8)
   {
      for(x=7;x&gt;=0;x--)
      {
         digi=pass[x];
	 sum=(sum + digi.charCodeAt(0)) * (x + 1);
      }
      
      document.getElementById("eti1").innerHTML="Valor a encontrar es 4684666 ----&gt; " + sum;
      if(sum==4684666)
      {	  
         document.getElementById("eti1").style.background="#2FF807"; //verde  
      }
      else
      {
         document.getElementById("eti1").style.background="#FA0404"; //rojo
      }
      
      d1 = pass[4];
      d2 = pass[3];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 1;
      document.getElementById("eti2").innerHTML= "digitos 5 y 4_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 1 = " + s + "  igual a cero";   
      if(s == 0)
      {
         document.getElementById("eti2").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti2").style.background="#FA0404";
      }
      
      d1 = pass[3];
      d2 = pass[1];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 1;
      document.getElementById("eti3").innerHTML= "digitos 4 y 2_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 1 = " + s + "  igual a cero";  
      if(s == 0)
      {
         document.getElementById("eti3").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti3").style.background="#FA0404";
      }      
      
      d1 = pass[1];
      d2 = pass[0];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 2;
      document.getElementById("eti4").innerHTML= "digitos 2 y 1_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 2 = " + s + "  igual a cero";  
      if(s == 0)
      {
         document.getElementById("eti4").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti4").style.background="#FA0404";
      }
	  
      d1 = pass[0];
      d2 = pass[5];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 7;
      document.getElementById("eti5").innerHTML= "digitos 1 y 6_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 7 = " + s + "  igual a cero"; 
      if(s == 0)
      {
         document.getElementById("eti5").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti5").style.background="#FA0404";
      }
	  
      d1 = pass[5];
      d2 = pass[6];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 2;
      document.getElementById("eti6").innerHTML= "digitos 6 y 7_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 2 = " + s + "  igual a cero";  
      if(s == 0)
      {
         document.getElementById("eti6").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti6").style.background="#FA0404";
      }
	  
      d1 = pass[6];
      d2 = pass[7];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0) - 2
      document.getElementById("eti7").innerHTML= "digitos 7 y 8_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " - 2 = " + s + "  igual a cero";  
      if(s == 0)
      {
         document.getElementById("eti7").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti7").style.background="#FA0404";
      }
	  
      d1 = pass[7];
      d2 = pass[2];
      s  = d1.charCodeAt(0) - d2.charCodeAt(0)
      document.getElementById("eti8").innerHTML= "digitos 8 y 3_____" + d1 + " - " + d2 + "_____" + d1.charCodeAt(0) + " - " + d2.charCodeAt(0) + " = " + s + "  igual a cero";  
      if(s == 0)
      {
         document.getElementById("eti8").style.background="#2FF807";  
      }
      else
      {
         document.getElementById("eti8").style.background="#FA0404";
      }
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>

<p></p><p>aquí les dejo una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMarBCxRJHF5ZLjTQz3rB0ufMD3q1t84MNlQMDb_FLMN6ojgrXBBDlAqh-ctrDFgVZtixJUGorNuG0yHpwLT2bs09qD3dzQuP91Zq5-CaCSk4t99yxHusA_V1WtpHOgILPlPSx8vvXUbMqTIMW7ADGafjKRZZjppLBOferYWFEbBOpQvNI4fzJS2G9kMk/s631/Captura%20de%20pantalla%202026-06-26%20142536.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="503" data-original-width="631" height="255" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMarBCxRJHF5ZLjTQz3rB0ufMD3q1t84MNlQMDb_FLMN6ojgrXBBDlAqh-ctrDFgVZtixJUGorNuG0yHpwLT2bs09qD3dzQuP91Zq5-CaCSk4t99yxHusA_V1WtpHOgILPlPSx8vvXUbMqTIMW7ADGafjKRZZjppLBOferYWFEbBOpQvNI4fzJS2G9kMk/s320/Captura%20de%20pantalla%202026-06-26%20142536.png" width="320" /></a></div>Así que ingresamos 8 dígitos y damos clic al botón y vamos calando letra por letra y hay nos muestra que dígitos está comparando y con cuanto nos hemos pasado en su valor negativo o positivo y cuando le atines se pondrá en verde<div><br /></div><div>El valor que encontraremos sera&nbsp;<span style="color: #2b00fe;">prestige </span>y verificamos en el programa de fuerza bruta&nbsp;</div><div><br /><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdQa3sqRvcbYitCaEKg_VrZJzReLjKBFBJ94vulDQ6p64jB3F9RK2eYVQu7vV9DrnwyKInddPCaYgN-5gySParJffVxyfjzZHUqq-dAtUKKZZBLwlXvMSsRR6ADOhxkGd0vfd7IAm5TdsFdtEVhyu000WnKb3gv_wiw_v4zMaR1rsB1t4ZlyM8qrV5gbo/s595/Captura%20de%20pantalla%202026-06-26%20143616.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="472" data-original-width="595" height="254" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdQa3sqRvcbYitCaEKg_VrZJzReLjKBFBJ94vulDQ6p64jB3F9RK2eYVQu7vV9DrnwyKInddPCaYgN-5gySParJffVxyfjzZHUqq-dAtUKKZZBLwlXvMSsRR6ADOhxkGd0vfd7IAm5TdsFdtEVhyu000WnKb3gv_wiw_v4zMaR1rsB1t4ZlyM8qrV5gbo/s320/Captura%20de%20pantalla%202026-06-26%20143616.png" width="320" /></a></div><br /><p>ahora lo aguardamos en el registro</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinjLmaZ8bIvyUdHkSaw538F9HF9MCcScZb_NOLwD0SaOSB2QKCAZ5A83KJuw6MPWXRz6QAjuxPBkFLfKmA1IQdQMO1uPpZucRKXVU74JUW1jN-apSpxBFm5igTqLWDLDGfuArrqd85M3l4hSMpo0NmFKZDa1QhDs6xoRzVg5vInlXfEpiufbXTOzffZUo/s675/Captura%20de%20pantalla%202026-06-26%20143846.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="276" data-original-width="675" height="164" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinjLmaZ8bIvyUdHkSaw538F9HF9MCcScZb_NOLwD0SaOSB2QKCAZ5A83KJuw6MPWXRz6QAjuxPBkFLfKmA1IQdQMO1uPpZucRKXVU74JUW1jN-apSpxBFm5igTqLWDLDGfuArrqd85M3l4hSMpo0NmFKZDa1QhDs6xoRzVg5vInlXfEpiufbXTOzffZUo/w400-h164/Captura%20de%20pantalla%202026-06-26%20143846.png" width="400" /></a></div><br /><p>Como nos sigue marcando error y no muestra el cartelito correcto así que ingresamos el valor 12345678 en el cuadro de texto y vemos que es comparado los primeros 4 dígitos por 61736964 y después los otros 4 por 72657473 así que juntamos los números así&nbsp; 72657473&nbsp; 61736964 y nos vamos a una página para pasarlos de hexadecimal a texto y nos da esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGUj7HUQ8DmlC3xedlLkMP4SEaqJMtpjcFAcCWFUpoe0MsB7XPLUAUdtAfQJo3Lw4-WqJY4Y-Z9L6wILxKnQesPqXkxU985FwdWnIfAAh0v-RkdB9iRgilEfQWPtI8u1fUZ2HNVZ-qJESKufSNGkP-MPqhr-Xrq4EavNzV1clhN_ChyJj8VNr5d0WD4Gg/s742/Captura%20de%20pantalla%202026-06-26%20144439.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="559" data-original-width="742" height="241" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGUj7HUQ8DmlC3xedlLkMP4SEaqJMtpjcFAcCWFUpoe0MsB7XPLUAUdtAfQJo3Lw4-WqJY4Y-Z9L6wILxKnQesPqXkxU985FwdWnIfAAh0v-RkdB9iRgilEfQWPtI8u1fUZ2HNVZ-qJESKufSNGkP-MPqhr-Xrq4EavNzV1clhN_ChyJj8VNr5d0WD4Gg/s320/Captura%20de%20pantalla%202026-06-26%20144439.png" width="320" /></a></div><br /><p>Como vemos nos da la palabra <span style="color: red;">retsasid</span>, pero la voltearemos porque el depurador x64dbg los lee al revés y nos queda la palabra <span style="color: red;">disaster</span></p><p>luego ingresamos ese valor al crackme y nos arroja esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgac5y93FBePH33K7ma8MWbakinDXYJjWmmarSKU-XwoV5laG4KHYZjo5Ka7az_CVjaS-PMduEADkhQd3JDu_P6pFthRB4rVYdjHg6whbF2OeO9OlGHsrRuuaNt3HxwY39TBK93xGxKQyyXzNn-Sa4jdao_-rcrs32oa4JG7qr54TAoY81rwEWPaRQ5yDM/s388/Captura%20de%20pantalla%202026-06-26%20144945.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="281" data-original-width="388" height="232" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgac5y93FBePH33K7ma8MWbakinDXYJjWmmarSKU-XwoV5laG4KHYZjo5Ka7az_CVjaS-PMduEADkhQd3JDu_P6pFthRB4rVYdjHg6whbF2OeO9OlGHsrRuuaNt3HxwY39TBK93xGxKQyyXzNn-Sa4jdao_-rcrs32oa4JG7qr54TAoY81rwEWPaRQ5yDM/s320/Captura%20de%20pantalla%202026-06-26%20144945.png" width="320" /></a></div><div><br /></div>Bueno creo que eso es todo espero les guste saludos Flamer<br /><p><br /></p></div>