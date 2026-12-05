---
layout: post
title: "Imprimir la serie fibonacci en python"
date: 2025-03-09
---

<p>Hola hoy les dejare un simple programa en python el cual imprime la&nbsp;serie fibonacci hasta n numeros, primeramente empesamos con un simple mensaje al usuario que es el siguiente</p><p><span style="color: #2b00fe;">print("Este simple programa imprime la serie de numeros fibonacci hasta n numeros, donde n es ingresado por el usuario\n\n")</span></p><p>despues ponemos <span style="color: #2b00fe;">try:</span> por si hay error de que el usuario ingrese un valor string osea letras en ves de un valor numerico, si sucede eso el programa marcara error y nos arrojara el siguiente mensaje como&nbsp;excepción</p><p><span style="color: #2b00fe;">except ValueError:</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;print("Variable n no definida...")&nbsp;&nbsp;</span></p><p>&nbsp;</p><p>si todo va bien nos pedira el valor n que es el numero de valores que quieras que sean imprimidos de la serie fibonacci bueno pedimos n asi</p><p><span style="color: #2b00fe;">n=int(input("dame el valor de n : "))</span></p><p>despues unicializamos las siguientes variables</p><p><span style="color: #2b00fe;">a=0</span></p><p><span style="color: #2b00fe;">b=0</span></p><p><span style="color: #2b00fe;">c=1</span></p><p>despues imprimimos el valor de b y c y restamos 2 a n</p><p><span style="color: #2b00fe;">print(b)</span></p><p><span style="color: #2b00fe;">print(c)</span></p><p><span style="color: #2b00fe;">n-=2</span></p><p>por ultimo creamos el ciclo for donde sera imprimido los valores de la serie</p><p><span style="color: #2b00fe;">for inicio in range(0,n): # ciclo for&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;a=b+c #a va hacer igual a b+c</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;print(a) #imprime a</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;b=c #pasa el valor de c a b</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp;c=a # pasa el valor de a a c</span></p><p>donde nos quedara el codigo completo asi</p><p>

</p><div style="background-color: #333333; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">print("Este simple programa imprime la serie de numeros fibonacci hasta n numeros, donde n es ingresado por el usuario\n\n")
try:
   n=int(input("dame el valor de n : "))
   a=0
   b=0
   c=1

   print(b)
   print(c)

   n-=2

   for inicio in range(0,n): # ciclo for 
     a=b+c
     print(a)
     b=c
     c=a
   
except ValueError:
     print("Variable n no definida...")
</code></pre></div>




<p></p><p><br /></p><p>ahora lo ejecutamos y nos muestra lo siguiente</p><p><br /></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIe205M-ZWODlkunay4w98SYTaRinWdKOkZaW_2VwT86aNhoeU5W4YICDl1GrdMfOtixmeHBI1GBOcVmaVwp_7wzMQGqXftospVISYctQd4Z8VSKvxzrrvSedDYMV0rjlJavIpYuIX2ea0GFWlmN9abPnGjwQHpgJ9H9sgGu3z_nxiXlP-HU3B4276YvM/s1109/hh.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="603" data-original-width="1109" height="217" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIe205M-ZWODlkunay4w98SYTaRinWdKOkZaW_2VwT86aNhoeU5W4YICDl1GrdMfOtixmeHBI1GBOcVmaVwp_7wzMQGqXftospVISYctQd4Z8VSKvxzrrvSedDYMV0rjlJavIpYuIX2ea0GFWlmN9abPnGjwQHpgJ9H9sgGu3z_nxiXlP-HU3B4276YvM/w400-h217/hh.png" width="400" /></a></div><br /><p>bueno espero y sea de su agrado saludos Flamer</p><p><br /></p>