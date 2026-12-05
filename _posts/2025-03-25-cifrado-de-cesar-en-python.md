---
layout: post
title: "Cifrado de cesar en python"
date: 2025-03-25
---

<p>Hola hoy haremos el codigo del cifrado de cesar en python tal como dice el titulo primero pedimos al usuario que nos de la frase y despues inicializamos la variable cadena con los caracteres correspondientes y un try por si pasa algun error</p><p><span style="color: #2b00fe;">try:</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;frase=input("Ingresa la frase a encriptar: ")</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;cadena="ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz0123456789"</span></p><p>luego le pedimos al usuario que ingrese el numero de caracteres a desplazar y preguntamos con un if si el valor que ingreso es menor a el numero de caracteres de la variable cadena, dicho valor se almacena en la variable p</p><p><span style="color: #2b00fe;">p=int(input("Dame el numero de caracteres a desplazar: "))&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;if p&lt;len(cadena):</span></p><p>si se cumple la condicion entrara al if y luego de eso incializamos las variables cifrado y posicion</p><p><span style="color: #2b00fe;">cifrado=""</span></p><p><span style="color: #2b00fe;">posicion=0</span></p><p>despues creamos un ciclo for para tomar cada caracter de uno en uno de la palabra frase y preguntar si se encuentra en la variable cadena con el comado if...aclaro la variable x es tipo string y toma el primer caracter, despues el segundo y asi sucesivamente y pregunta en el if si se encuentra en la variable cadena, si entra en el if tomamos la posicion donde se encuentra en la variable cadena y nos desplazamos el numero de veces que dijo el usuario y toma el nuevo caracter de la variable cadena y la almacena o lo concatena en la variable cifrado</p><p><span style="color: #2b00fe;">for x in frase: </span><span style="color: #6aa84f;">#ciclo for toma caracter por caracter con la variable x</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;if x in cadena:</span><span style="color: #6aa84f;"> #pregunta si el caracter tomado de frase se encuentra en la variable cadena</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;posicion=(cadena.index(x)+p) </span><span style="color: #6aa84f;">#encuentra la posicion de el caracter en la variable cadena y le suma el numero de desplazamiento dado por el usuario</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;cifrado+=cadena[posicion] </span><span style="color: #6aa84f;">#concatena el nuevo caracter en la variable cifrado</span></p><p>por ultimo imprimimos el resultado del cifrado con el comando print y si sucede algun error</p><p><span style="color: #2b00fe;">&nbsp;print("texto cifrado: ",cifrado)</span></p><p><span style="color: #2b00fe;">else:&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; print("Error fuera de rango")&nbsp;&nbsp;</span></p><p><span style="color: #2b00fe;">except ValueError:</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;print("Error al ingresar algun dato")</span></p><p><br /></p><p>aqui les dejo el codigo completo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">try:
   frase=input("Ingresa la frase a encriptar: ")
   cadena="ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz0123456789"
   
   p=int(input("Dame el numero de caracteres a desplazar: "))   
   if p&lt;len(cadena):
      cifrado=""
      posicion=0
      
      for x in frase:
         if x in cadena:
            posicion=(cadena.index(x)+p) 
            cifrado+=cadena[posicion]
      print("texto cifrado: ",cifrado)
   else: 
      print("Error fuera de rango")  
except ValueError:
   print("Error al ingresar algun dato")
</code></pre></div>




<p></p><p>aqui una foto del codigo en ejecucion</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEglaBs8MjxyXJXyUuHD-EAvtw1Ml_qojZUEICwY4M08kZlbXQ4fEomk_SZRqlxNpGDCGGoamzObETNqcarO9rF2QQ7qrNUtLnn9_BINrlyjNgSTNpGgzFXdMREpJsjLms3Nfiyo7wU7RHd3qxPW_TwtiuWT9a8TV0qI9ZmhrCyNuPeGWHsvQgZeqVv6M9Q/s1115/ddd.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="487" data-original-width="1115" height="280" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEglaBs8MjxyXJXyUuHD-EAvtw1Ml_qojZUEICwY4M08kZlbXQ4fEomk_SZRqlxNpGDCGGoamzObETNqcarO9rF2QQ7qrNUtLnn9_BINrlyjNgSTNpGgzFXdMREpJsjLms3Nfiyo7wU7RHd3qxPW_TwtiuWT9a8TV0qI9ZmhrCyNuPeGWHsvQgZeqVv6M9Q/w640-h280/ddd.png" width="640" /></a></div><br /><p><br /></p><p>bueno saludos Flamer y espero les sea de su agrado</p><p><br /></p>