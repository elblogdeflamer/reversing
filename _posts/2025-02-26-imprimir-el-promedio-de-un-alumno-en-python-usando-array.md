---
layout: post
title: "Imprimir el promedio de un alumno en python usando array"
date: 2025-02-26
---

<p>Hola aqui les dejo un pequeño programa para calcular el promedio de un alumno usando python, es sencillo de comprender para los que se inician en este lenguaje</p><p>bueno primero pedimos el numero de materias del alumno asi</p><p><span style="color: #2b00fe;">alumno=int(input("dame la cantidad de materias: "))</span></p><p>despues inicializamos una variable a cero y declaramos un array</p><p><span style="color: #2b00fe;">cali=0&nbsp;</span></p><p><span style="color: #2b00fe;">nombres=[]</span></p><p>despues declaramos un ciclo for el cual pide el nombre de las materias y las almacena en un array y pide la calificacion de dicha materia para despues sumarla a la variable cali</p><p><span style="color: #2b00fe;">for materia in range(0,alumno):&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;nom=input("dame el nombre de la materia "+ str(materia+1) + " : ")&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;nombres.append(nom)&nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;c=int(input("dame la calificacion de la materia " + nom + " : "))&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;cali+=c</span></p><p>saliendo del ciclo for calculamos el promedio dividiendo la suma de las calificaciones de cada materia entre el numero de ellas, la suma se encuentra en la variable cali y el numero de materias en la variable alumno</p><p><span style="color: #2b00fe;">cali=cali/alumno</span></p><p>por ultimo imprimimos los resultados usando el comando print</p><p><span style="color: #2b00fe;">print("tu promedio de las " + str(len(nombres)) + " es: " + str(cali))</span></p><p>bueno aqui les dejo el codigo completo</p><p>
  
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">
#pedimos la cantidad de materias con input y se almacena en la variable alumno
alumno=int(input("dame la cantidad de materias: "))
cali=0 # inicializamos la variable en 0 
nombres=[] #declaramos el array de nombres

for materia in range(0,alumno): # ciclo for 
   nom=input("dame el nombre de la materia "+ str(materia+1) + " : ") # pedimos el nombres de materias
   nombres.append(nom) # agragamos el nombre de la materia al array   
   c=int(input("dame la calificacion de la materia " + nom + " : ")) #pedimos la calificacion
   cali+=c # sumamos la calificacion

cali=cali/alumno # lo dividimos para calcular el promedio

print("tu promedio de las " + str(len(nombres)) + " es: " + str(cali)) #imprimimos el resultado
</code></pre></div>


<p></p><p><br /></p><p>bueno espero les alla gustado saludos flamer</p><p><br /></p>