---
layout: post
title: "Crear el triangulo de pascal en python y javascript"
date: 2025-03-23
---

<p>Hola ahora veremos como crear el triangulo de pascal, primero lo haremos en python despues en html y javascript.</p><p>como dije primero en python asi que pedimos el numero de lineas asi</p><p><span style="color: #2b00fe;">try:</span> <span style="color: #6aa84f;">#aqui ponemos un try por si el usuario ingresa un valor no numerico</span></p><p><span style="color: #2b00fe;">lineas=int(input("Dame el numero de lineas: "))</span></p><p>&nbsp;despues creamos un for el ciclo se repetira segun el numero de lineas del triangulo</p><p><span style="color: #2b00fe;">for x in range(lineas):</span></p><p>dentro de este se encuentran 2 for anidados, el primero es para poner los espacios en blanco asi</p><p><span style="color: #2b00fe;">for e in range(lineas-x+1):</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;print(end=" ")&nbsp;</span></p><p>despues inicializamos la variable valor a 1 y el segundo for imprime la linea de la piramide correspondiente con el comado print y el valor de la variable valor mas un espacio y se calcula el siguiente valor de la linea con la formula dentro del for</p><p><span style="color: #2b00fe;">valor=1&nbsp;</span></p><p>&nbsp; &nbsp; &nbsp; <span style="color: #2b00fe;">for y in range(0,x+1):</span>&nbsp; <span style="color: #6aa84f;">#for anidado</span></p><p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp;<span style="color: #2b00fe;">print(valor," ",end="")</span> <span style="color: #6aa84f;">#imprime la variable valor</span></p><p>&nbsp; &nbsp; &nbsp; &nbsp; <span style="color: #2b00fe;">&nbsp;valor=int(valor*(x-y)/(y+1))</span> <span style="color: #6aa84f;">#formula para calcular el valor siguiente de la linea de la piramide</span></p><p>saliendo del for se usa print para un salto de linea y mas abajo la excepción</p><p><span style="color: #2b00fe;">&nbsp;print("")&nbsp; &nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">except ValueError:</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;print("Error al ingresar algun dato")&nbsp;</span></p><p>bueno aqui les dejare el codigo completo</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">try:
   lineas=int(input("Dame el numero de lineas: "))
   for x in range(lineas):              
      for e in range(lineas-x+1):
         print(end=" ") 
      valor=1 
      for y in range(0,x+1):  
         print(valor," ",end="") 
         valor=int(valor*(x-y)/(y+1))
      print("")     
except ValueError:
   print("Error al ingresar algun dato")
</code></pre></div>



<p></p><p>bueno ami no me gusta ese asunto de usar la formula y otra cosa se distorciona si pones valores altos asi quedaria como se muestra en la imagen si lo ejecutamos</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjne18W8FMAdHVReFb2ppRcOnbv0jhz7NSivhn1UUVKOK9lrb5owRmwXI42jyOvOyB9rfgVp6Slr0ajY81hJzse1qhqcDQvuOXpU_Iy6azverBmQmSCpakFDPaA0uzDU3Pk1bISd5mAa09VhE-h_8sg7TBTsEjWfWAKNMFMalbqmwlYA7oO9sQPOVfD0hs/s577/ddd.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="363" data-original-width="577" height="251" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjne18W8FMAdHVReFb2ppRcOnbv0jhz7NSivhn1UUVKOK9lrb5owRmwXI42jyOvOyB9rfgVp6Slr0ajY81hJzse1qhqcDQvuOXpU_Iy6azverBmQmSCpakFDPaA0uzDU3Pk1bISd5mAa09VhE-h_8sg7TBTsEjWfWAKNMFMalbqmwlYA7oO9sQPOVfD0hs/w400-h251/ddd.png" width="400" /></a></div><br /><p><br /></p><p><br /></p><p>asi que hice mi version en html y javascript y un poco mas visual aqui el codigo y este no usa la formula de python</p><p>asi que primero creamos el cuadro de texto, el boton, el div y la marquesina y lo centramos asi</p><p><span style="color: #2b00fe;">&lt;html&gt;</span></p><p><span style="color: #2b00fe;">&lt;head&gt;&lt;title&gt;triangulo de pascal&lt;/title&gt;</span></p><p><span style="color: #2b00fe;">&lt;/head&gt;</span></p><p><span style="color: #2b00fe;">&lt;body&gt;</span></p><p><span style="color: #2b00fe;">&lt;marquee&gt;Creando el triangulo de pascal ...::::By Flamer::::...&lt;/marquee&gt;</span></p><p><span style="color: #2b00fe;">&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;center&gt;</span></p><p><span style="color: #2b00fe;">Ingresa el numero de filas:&lt;input type="text" id="long" style="text-align:center;"&gt;&lt;input type="button" value="Generar" onclick="Generar()"&gt;&lt;br&gt;&lt;br&gt;</span></p><p><span style="color: #2b00fe;">&lt;div id="tri"&gt;&lt;/div&gt;</span>&nbsp;</p><p>dentro de la etiqueta &lt;script&gt; creamos la funcion generar</p><p><span style="color: #2b00fe;">&lt;script&gt;</span></p><p><span style="color: #2b00fe;">function Generar() //funcion generar</span></p><p><span style="color: #2b00fe;">{</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;var largo=document.getElementById("long").value </span><span style="color: #6aa84f;">//inicializamos la variable valor a el numero dado por el usuario</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;var code="",a=0,b=0,c="",d="" </span><span style="color: #6aa84f;">//declaramos las variables a usar mas adelante</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; for(var x=0;x&lt;largo;x++) </span><span style="color: #6aa84f;">//ciclo for y otro ciclo for anidado para crear los cuadros de textos</span></p><p><span style="color: #2b00fe;">&nbsp; {</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;for(var y=0;y&lt;=x;y++) </span><span style="color: #6aa84f;">//for anidado</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; code+="&lt;input type='text' id='" + x + "-" + y + "' style='background-color:black;color:white;width:50;height:50;text-align:center;'&gt;"</span><span style="color: #6aa84f;"> //creo los cuadros de textos y se almasenan en la variable code</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span> code+="&lt;br&gt;" </span><span style="color: #6aa84f;">//inserto un salto de linea</span></span></p><p><span style="color: #2b00fe;">&nbsp; }</span></p><p><span style="color: #2b00fe;">&nbsp; document.getElementById("tri").innerHTML=code </span><span style="color: #6aa84f;">//inserto los cuadros de texto creados en el div</span></p><p><br /></p><p>bueno ahora creamos otros for y for anidados para ingresar los valores a la piramide de pascal</p><p><span style="color: #2b00fe;">for(x=0;x&lt;largo;x++) </span><span style="color: #6aa84f;">//este for se repite segun la cantidad de lineas</span></p><p><span style="color: #2b00fe;">&nbsp; {</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;for(y=0;y&lt;=x;y++) </span><span style="color: #6aa84f;">//este for anidado se repite segun el valor de x, o sea segun el numero de cuadros de la linea</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span> {</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp; &nbsp; if(y==0) </span><span style="color: #6aa84f;">//if que pregunta si la variable "y" es igual a cero si es asi entra e ingresa el valor de 1 al cuadro espesifico</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>{</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;document.getElementById(x + "-" + y).value=1 </span><span style="color: #6aa84f;">//aqui ingresa 1 al cuadro correspondiente</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>}</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>else if(y==x)</span></span><span style="color: #6aa84f;">//if que pregunta si la variable "y" es igual a "x" si es asi entra e ingresa el valor de 1 al cuadro espesifico</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>{</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;document.getElementById(x + "-" + y).value=1&nbsp;</span></span><span style="color: #6aa84f;">//aqui ingresa 1 al cuadro correspondiente</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>}</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>else if(y==1 || (y+1)==x) </span><span style="color: #6aa84f;">//if que pregunta si la variable "y" es igual a 1 o si la variable "y+1" es igual a "x" si es asi el cuadro especifico de la piramide valdra x, si se cumple alguna de las condiciones entra al if</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>{</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; document.getElementById(x + "-" + y).value=x </span><span style="color: #6aa84f;">//ingresa el valor de x a el cuadro</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>}</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>else if(document.getElementById(x + "-" + y).value=="") </span><span style="color: #6aa84f;">//if que pregunta si el cuadro a seguir esta vacio, si es asi entra</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>{</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;a=x-1 </span><span style="color: #6aa84f;">//le resta 1 a x</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;b=y-1 </span><span style="color: #6aa84f;">//le resta 1 a y</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;c=document.getElementById(a + "-" + b).value </span><span style="color: #6aa84f;">//le pasa el valor de ese cuadro a la variable c</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;d=document.getElementById(a + "-" + y).value&nbsp;</span></span><span style="color: #6aa84f;">//le pasa el valor de ese cuadro a la variable d</span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>&nbsp; &nbsp;document.getElementById(x + "-" + y).value=parseInt(c)+ parseInt(d) </span><span style="color: #6aa84f;">//suma los cuadros que se encuentran arriba de el cuadro que estamos para calcular el valor de este</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">		</span>}</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span> }</span></span></p><p><span style="white-space: normal;"><span style="color: #2b00fe;"><span style="white-space: pre;">	</span>&nbsp;</span></span></p><p><span style="color: #2b00fe;">&nbsp; }&nbsp;&nbsp;</span></p><p>bueno aqui el codigo completo</p><p>

</p><div style="background-color: #333333; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;triangulo de pascal&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee&gt;Creando el triangulo de pascal ...::::By Flamer::::...&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Ingresa el numero de filas:&lt;input type="text" id="long" style="text-align:center;"&gt;&lt;input type="button" value="Generar" onclick="Generar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;div id="tri"&gt;&lt;/div&gt;

&lt;script&gt;
function Generar()
{
   var largo=document.getElementById("long").value
   var code="",a=0,b=0,c="",d=""
   
  for(var x=0;x&lt;largo;x++)
  {
     for(var y=0;y&lt;=x;y++)
	 {
	    code+="&lt;input type='text' id='" + x + "-" + y + "' style='background-color:black;color:white;width:50;height:50;text-align:center;'&gt;"
	 }
	 code+="&lt;br&gt;"
  }
  document.getElementById("tri").innerHTML=code
  
  for(x=0;x&lt;largo;x++)
  {
     for(y=0;y&lt;=x;y++)
	 {
	    if(y==0)
		{
		   document.getElementById(x + "-" + y).value=1
		}
		else if(y==x)
		{
		   document.getElementById(x + "-" + y).value=1
		}
		else if(y==1 || (y+1)==x)
		{
		  document.getElementById(x + "-" + y).value=x 
		}
		else if(document.getElementById(x + "-" + y).value=="")
		{
		   a=x-1
		   b=y-1
		   c=document.getElementById(a + "-" + b).value
		   d=document.getElementById(a + "-" + y).value
		   document.getElementById(x + "-" + y).value=parseInt(c)+ parseInt(d)
		}
	 }
	 
  }  
}
&lt;/script&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>


<p></p><p><br /></p><p>ahora una imagen de este</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivAHx7nZ9fBbTkignHxIbeBL1kWipt4qDviQPAoWawkVOgVM2OPx8S039AWNRqLFT90yMcEKZx47P0GVb-J6YUMuR8BKfNtjDKxiip3uYGDm2NObkzyhhUw1_mx-lpcb8Y9y7aIf-GSftJJijblrxXT6cDyKhceI6ryVI0vKHAI_hY_zeNUCnpa_r6ab4/s763/ddd.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="617" data-original-width="763" height="324" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivAHx7nZ9fBbTkignHxIbeBL1kWipt4qDviQPAoWawkVOgVM2OPx8S039AWNRqLFT90yMcEKZx47P0GVb-J6YUMuR8BKfNtjDKxiip3uYGDm2NObkzyhhUw1_mx-lpcb8Y9y7aIf-GSftJJijblrxXT6cDyKhceI6ryVI0vKHAI_hY_zeNUCnpa_r6ab4/w400-h324/ddd.png" width="400" /></a></div><br />&nbsp;nota: no ingresen valores muy altos por que no caberan en pantalla<p></p><p>bueno saludos y espero les halla gustado flamer</p><p><br /></p><p><br /></p><p><br /></p>