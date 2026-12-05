---
layout: post
title: "Leer n numero de personas y ordenarlos por edades de menor a mayor en python usando array, clases y objectos"
date: 2025-03-12
---

<p>Hola amigos hoy les dejare un codigo simple el cual es leer un numero n de personas con sus nombres y edades, despues acomodarlas de menor a mayor todo esto lo haremos usando python bueno empesemos</p><p>primero crearemos el archivo llamado persona.py, donde esta la usaremos como clase la cual contendra los siguiente</p><p><span style="color: #2b00fe;">class person:</span></p><p>en esa linea declaramos la clase person&nbsp; no se les olvide poner los dos puntos, despues declaramos la funcion __init__ la cual inicialisara las variables que se encuentran en esa funcion y que utilisaremos que son el nombre y la edad</p><p><span style="color: #2b00fe;">def __init__(self,nombre,edad):</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;self.nombre=nombre</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;self.edad=edad</span></p><p>por ultimo declaramos la funcion __repr__ la cual la usaremos para imprimir todos los valores del array de la clase&nbsp; que usaremos</p><p><span style="color: #2b00fe;">def __repr__(self):</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; return str(self.__dict__)</span></p><p>y si se preguntan que es self este hace referencia al contenido del objecto en la clase, en fin es complicado de explicar para mi ya que soy iniciado en este lenguaje pero en google lo pueden buscar....El codigo completo de la clase quedaria asi</p><p>


</p><div style="background-color:white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">class person:
   def __init__(self,nombre,edad):
      self.nombre=nombre
      self.edad=edad
   def __repr__(self):
      return str(self.__dict__)
</code></pre></div>


<p></p><p>ahora creamos el archivo main.py y la primera linea sera importar la clase que creamos anteriormente asi</p><p><span style="color: #2b00fe;">import persona</span></p><p>despues ponemos un&nbsp;try: por si el usuario en ves de ingresar un valor numerico ingresa una cadena o string se ejecutara el siguiente codigo</p><p><span style="color: #2b00fe;">except ValueError:</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;print("Error al ingresar algun dato")&nbsp;</span></p><p>despues pedimos el numero de personas a ingresar y declaramos el arreglo llamando&nbsp; p</p><p><span style="color: #2b00fe;">num=int(input("Dame el numero de personas: "))</span></p><p><span style="color: #2b00fe;">p=[]</span></p><p>seguido de eso agregamos un ciclo for donde pediremos que ingrese el nombre de la persona y su edad y agragndola al arreglo o array</p><p><span style="color: #2b00fe;">for n in range(0,num): </span><span style="color: #6aa84f;">#ciclo for de 0 a numero de personas</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; nom=input("Dame su nombre: ") </span><span style="color: #6aa84f;">#pide el nombre y lo almasena en nom</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; eda=int(input("Dame su edad: ")) </span><span style="color: #6aa84f;">#pide la edad y lo almacena en eda</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; p.append(persona.person(nom,eda)) </span><span style="color: #6aa84f;">#aqui lo agregamos al array</span></p><p>despues ordenaremos el array segun la edad de cada persona de menor a mayor usando el comando sorted, el cual lleba los siguientes parametros p que es el array de personas y key=lambda x que es una funcion que se considera&nbsp;concisa y anonima en python la cual lleva como argumento la variable x y le indicamos x.edad para que ordene los datos de menor a mayor edad</p><p><span style="color: #2b00fe;">res = sorted(p,key=lambda x: x.edad)</span></p><p>por ultimo imprimimos el array con el comando print</p><p><span style="color: #2b00fe;">print(res)</span></p><p>el codigo completo quedaria asi</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">import persona
try:
   num=int(input("Dame el numero de personas: "))
   p=[]

   for n in range(0,num):
      nom=input("Dame su nombre: ")
      eda=int(input("Dame su edad: "))
      p.append(persona.person(nom,eda))
   
   res = sorted(p,key=lambda x: x.edad)
   print(res)
except ValueError:
   print("Error al ingresar algun dato") 
</code></pre></div>



<p></p><p>otra cosa los archivos tanto como main.py y persona.py deben estar en la misma carpeta yo para este ejemplo los puse en el escritorio pero pueden ponerlos donde gusten...asi quedaria la salida</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8JvW1pMAkvsTyxL1VWX7e2cYw7vurCFFshyZiJeUumuwaL1Th1RwjLnB5cQRezUHjMFAoQ7VzhCs9st-o1KN_a5YoeAAgDUwTflyQTeMg4Cy1m9uq056lEVVzdLoEALTOLoM_Py8goIMYEPCOpqBjjk_CE8LiupuQvPla1w-8xRvPbdjfMV9u7bH5DKc/s1123/hh.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="625" data-original-width="1123" height="223" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8JvW1pMAkvsTyxL1VWX7e2cYw7vurCFFshyZiJeUumuwaL1Th1RwjLnB5cQRezUHjMFAoQ7VzhCs9st-o1KN_a5YoeAAgDUwTflyQTeMg4Cy1m9uq056lEVVzdLoEALTOLoM_Py8goIMYEPCOpqBjjk_CE8LiupuQvPla1w-8xRvPbdjfMV9u7bH5DKc/w400-h223/hh.png" width="400" /></a></div><br /><p>bueno saludos flamer y espero les guste</p><p><br /></p><p>Nota: no pondre nada relacionado con crackmes o reversing por que tengo miedo que me eliminen el blog ya que son temas que parese a google no le gusta que toquen, solo pondre algunos programas cosas simples y tampoco nada de hacking</p><p>&nbsp;</p>