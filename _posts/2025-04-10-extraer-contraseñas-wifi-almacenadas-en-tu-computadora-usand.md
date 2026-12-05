---
layout: post
title: "Extraer contraseñas Wifi almacenadas en tu computadora usando vbscript y javascript"
date: 2025-04-10
---

<p>Hola amigos hoy les dejare 2 codigos uno en vbscript y el otro en javascript con html, sirven para extraer las contraseñas wifi almacenadas en la computadora...primero empesemos con el de vbscript aqui lo primero.</p><p>con dim declaramos las variables a usar y con set creamos el objecto shell y exec1 este ultimo objecto&nbsp; ejecuta un comando cmd para extraer los perfiles de redes wifi</p><p><span style="color: #2b00fe;">option explicit</span></p><p><span style="color: #2b00fe;">dim shell,exec1,exec2,datos1,datos2,posicion1,posicion2</span></p><p><span style="color: #2b00fe;">set shell=CreateObject("wscript.shell")</span></p><p><span style="color: #2b00fe;">set exec1=shell.exec("cmd /c netsh wlan show profile")</span></p><p>creamos un ciclo do while y leemos linea por linea del texto extraido con el metodo StdOut.ReadLine() del objecto exec1 y se almacena en la variable datos1, despues inicializamos la variable posicion1&nbsp;</p><p><span style="color: #2b00fe;">do&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;datos1=exec1.StdOut.ReadLine()&nbsp;&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;posicion1="&nbsp; &nbsp; Perfil de todos los usuarios</span>&nbsp; &nbsp; &nbsp;: "</p><p>luego ponemos un if para preguntar si en la linea extraida que es la variable datos1 se encuentra el valor de la variable posicion1, si es asi entra y remplaza el valor de la variable datos1 por nulo que dando asi el nombre de la red wifi en la variable datos1, ya que tenemos el nombre de la red wifi ejecuta otro comando cmd para extraer los datos de esa red wifi&nbsp; &nbsp;</p><p><span style="color: #2b00fe;">if instr(datos1,posicion1) Then</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; datos1=Replace(datos1,posicion1,"")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; set exec2=shell.exec("cmd /c netsh wlan show profile " &amp; chr(34) &amp; datos1 &amp; chr(34) &amp; " key=clear")</span></span></p><p>dentro del if seguimos y mas adelante creamos otro ciclo do while anidado el cual leera linea por linea con el metodo StdOut.ReadLine() del objecto exec2 y almasenandolo en la variable datos2 seguido se inicializa la variable posicion2</p><p><span style="color: #2b00fe;">do&nbsp;</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;">&nbsp; &nbsp; datos2=exec2.StdOut.ReadLine()</span></span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; posicion2="&nbsp; &nbsp; Contenido de la clave&nbsp; : "&nbsp; &nbsp;</span></p><p>seguimos y ponemos otro if donde este pregunta si en la linea extraida se encuentra el valor de la variable posicion2, si es asi entra y remplaza el contenido de la variable datos2 por nulo quedando asi solo la clave de la red wifi y ponemos un mensaje en pantalla que imprime el valor de la variable datos1 que es el nombre de la red wifi y la variable datos2 que es la clave wifi</p><p><span style="color: #2b00fe;">if instr(datos2,posicion2) then&nbsp;</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;datos2=Replace(datos2,posicion2,"")</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;msgbox "La La Password De La Red " &amp; datos1 &amp; "&nbsp; es : " &amp; datos2</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;">end if</span></span></p><p>por ultimo ponemos el cierre de los ciclos do while, los cuales finalizan hasta leer la ultima linea estraida del comando cmd</p><p>&nbsp; &nbsp; &nbsp;<span style="color: #2b00fe;"> loop while not exec2.StdOut.atEndofStream <span style="white-space: pre;">	</span>&nbsp;&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;end if</span></p><p><span style="color: #2b00fe;">loop while not exec1.StdOut.atEndofStream</span></p><p>aqui el codigo completo en vbscript solo copean y pegan en bloc de notas y guardan como wifi.vbs</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim shell,exec1,exec2,datos1,datos2,posicion1,posicion2

set shell=CreateObject("wscript.shell")
set exec1=shell.exec("cmd /c netsh wlan show profile")

do 
   datos1=exec1.StdOut.ReadLine()  
   posicion1="    Perfil de todos los usuarios     : "
   
   if instr(datos1,posicion1) Then
	  datos1=Replace(datos1,posicion1,"")
	  set exec2=shell.exec("cmd /c netsh wlan show profile " &amp; chr(34) &amp; datos1 &amp; chr(34) &amp; " key=clear")
      
	  do 
	     datos2=exec2.StdOut.ReadLine()
         posicion2="    Contenido de la clave  : "
	
		 if instr(datos2,posicion2) then 
		    datos2=Replace(datos2,posicion2,"")
		    msgbox "La La Password De La Red " &amp; datos1 &amp; "  es : " &amp; datos2
		 end if
      
	  loop while not exec2.StdOut.atEndofStream 	  
   
   end if
   
loop while not exec1.StdOut.atEndofStream
</code></pre></div>



<p></p><p>bueno como dije al principio son dos codigos el segundo se los dejare pero no lo explicare ya que es igual su funcionamiento esta hecho en html y javascript aqui el codigo, solo copean y pegan en el bloc de notas como wifi.hta</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Wifi Password&lt;/title&gt;
&lt;body&gt;

&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;textarea id="resultados" cols="90" rows="20"&gt;&lt;/textarea&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Extraer Password Wifi" onclick="pass()"&gt;
&lt;/center&gt;
&lt;script&gt;
function pass()
{   
   var exec2,posicion1,posicion2,datos1,datos2
   var shell=new ActiveXObject("wscript.shell")
   var exec1=shell.exec("cmd /c netsh wlan show profile")


   do
   {
      datos1=exec1.StdOut.ReadLine()
      posicion1="    Perfil de todos los usuarios     : "
   
      if(datos1.indexOf(posicion1)!=-1)
      { 
         datos1=datos1.replace(posicion1,"")
	     exec2=shell.exec("cmd /c netsh wlan show profile " + String.fromCharCode(34) + datos1 + String.fromCharCode(34) + " key=clear")
	     do 
	     {
	        datos2=exec2.StdOut.ReadLine()
		    posicion2="    Contenido de la clave  : "
		    if(datos2.indexOf(posicion2)!=-1)
		    {
		       datos2=datos2.replace(posicion2,"")
			   document.getElementById("resultados").value+="La Password De La Red " + datos1 + "  es : " + datos2 + "\n"
		    }
	     }while(!exec2.StdOut.atEndofStream) 
      }
   }while(!exec1.StdOut.atEndofStream)
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>


<p></p><p>bueno eso es todo si tienen errores comentar para corregirlos ya que no soy perfecto saludos Flamer</p><p><br /></p>