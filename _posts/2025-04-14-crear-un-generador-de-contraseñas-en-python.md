---
layout: post
title: "Crear un generador de contraseñas en python"
date: 2025-04-14
---

<p>Hola amigos hoy crearemos un generador de contraseñas en python, ya que estoy aprendiendo este lenguaje se me hiso interesante crear uno ya que podria servir para ser los keygen asi que empesamos</p><p>primero importamos las librerias a usar</p><p><span style="color: #2b00fe;">from tkinter import Tk,Label,Button,Entry</span></p><p><span style="color: #2b00fe;">from functools import partial&nbsp;</span></p><p><span style="color: #2b00fe;">import tkinter as tk</span></p><p><span style="color: #2b00fe;">import random</span></p><p>luego crearemos la ventana con sus dimensiones, con su titulo y color asi</p><p><span style="color: #2b00fe;">ventana=Tk()</span></p><p><span style="color: #2b00fe;">ventana.title("Password Generator")</span></p><p><span style="color: #2b00fe;">ventana.geometry("600x200")</span></p><p><span style="color: #2b00fe;">ventana.config(bg="black")</span>&nbsp;</p><p>despues creamos una etiqueta que tendra como contenido password y declaramos su color de fondo,su color de letra, ancho, alto y posicion</p><p><span style="color: #2b00fe;">etiqueta=Label(ventana,text="Password:",bg="black",fg="white")</span></p><p><span style="color: #2b00fe;">etiqueta.place(x=100,y=5,width=70,height=30)</span></p><p>despues creamos el cuadro de texto donde se mostraran las contraseñas y con las mismas caracteristicas, ancho,color de fondo,color de letra,ancho,alto y posicion</p><p><span style="color: #2b00fe;">texto=Entry(ventana,bg="black",fg="white",justify="center")</span></p><p><span style="color: #2b00fe;">texto.place(x=180,y=10,width=300,height=20)</span></p><p>luego inicializamos la variable t en nulo</p><p><span style="color: #2b00fe;">t=""</span></p><p>despues cremos 2 botones el cual uno sera para detener el generador de contraseñas y otro para generarlas automaticamente asi</p><p><span style="color: #2b00fe;">boton1=Button(text="Generar",bg="black",fg="white",command=partial(inicio,"0"))</span></p><p><span style="color: #2b00fe;">boton1.place(x=200,y=50)</span></p><p><span style="color: #2b00fe;">boton2=Button(text="Detener",bg="black",fg="white",command=partial(inicio,"1"))</span></p><p><span style="color: #2b00fe;">boton2.place(x=300,y=50)</span></p><p>estos botones al darle clic mandan llamar a una funcion llamada inicio, por ultimo mandamos llamar al metodo mainloop() de la ventana</p><p><span style="color: #2b00fe;">ventana.mainloop()</span></p><p>asi que ahora pasaremos a crear las funciones primero haremos la funcion inicio esta</p><p><span style="color: #2b00fe;">def inicio(n):</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; global t</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; t=n</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; if t=="0":</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp;t="0"&nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp;etiqueta.after(100,star)</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; elif t=="1":</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp;t="1"&nbsp; &nbsp;</span></p><p>la variable t la usaremos como variable global para que pueda ser usada dentro de las fucniones, la funcion inicio recibe un valor y ese valor puede ser 0 o 1 cuando lo reciva se lo pasa a la variable global t y esta es comparada en el if si es igual a 0 ejecuta la funcion star la cual veremos adelante y es la encargada de generar las contraseñas y si es 1 no hace nada solo me asegure que si se vuelve a ejecutar la funcion inicio t siguiera valiendo 1 y deje de generar contraseñas...ahora pasamos a la funcion star</p><p><span style="color: #2b00fe;">def star():</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; cadena="ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz0123456789"</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; n=random.randrange(15,30) </span><span style="color: #6aa84f;">#genera un numero al azar desde 15 a 30 que sera la longitud de la contraseña</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; largo=len(cadena) </span><span style="color: #6aa84f;">#optiene la longitud de la variable cadena</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; clave="" </span><span style="color: #6aa84f;">#inicializa la variable en nulo</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; valor=texto.get() </span><span style="color: #6aa84f;">#extrae el contenido del campo de texto</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; if valor!="":</span><span style="color: #6aa84f;"> #pregunta si es diferente de nulo</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp; texto.delete(0,tk.END) </span><span style="color: #6aa84f;">#borra el contenido del campo de texto</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; for x in range(0,n): </span><span style="color: #6aa84f;">#ciclo for se repite segun el valor de n</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp;digito=random.randrange(0,largo) </span><span style="color: #6aa84f;">#genera un numero al azar desde 0 a la longitud de la variable cadena</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; &nbsp; &nbsp;clave+=cadena[digito:digito+1] </span><span style="color: #6aa84f;">#extrae el digito de la variable cadena y lo concatena en la variable clave</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; texto.insert("end",clave) </span><span style="color: #6aa84f;">#inserta el valor de la variable clave al campo de texto&nbsp;</span><span style="color: #2b00fe;"> &nbsp; &nbsp;</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; inicio(t) </span><span style="color: #6aa84f;">#manda llamar la funcion inicio</span></p><p>lo que hace esta funcion es inicializar la variable cadena con todos los digitos a usar en las contraseñas, yo puse esos solo para el ejemplo ustedes pueden agregarle mas como paréntesis u otros signos.</p><p>bueno despues inicializa la variable n en un rango de 15 a 30 digitos que es la longitud de la contraseña a generar, seguimos inicializando la variable largo que toma la longitud de la variable cadena y la variable clave es inicializada en nulo.</p><p>despues extraemos lo que contiene el campo de texto y lo pasamos a la variable valor y pregunta si es diferente de nulo con el comando if y si esta nulo sigue no entra al if pero si entra es borrado el contenido del campo texto.</p><p>luego entra al for donde la variable digito toma una posicion al azar con el comando random desde 0 a la longitud de la variable cadena y despues extraemos ese digito de la variable cadena y se le concatena a la variable clave....Saliendo del for al cuadro de texto se le incerta el valor de la variable clave que es la contraseña que se genero al azar para despues mandar llamar la funcion inicio.</p><p>bueno aqui el codigo completo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">from tkinter import Tk,Label,Button,Entry
from functools import partial 
import tkinter as tk
import random

def star():
    cadena="ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz0123456789"
    n=random.randrange(15,30)
    largo=len(cadena)
    clave=""
    valor=texto.get()
    
    if valor!="":
        texto.delete(0,tk.END)
    
    for x in range(0,n):
       digito=random.randrange(0,largo)
       clave+=cadena[digito:digito+1]
    texto.insert("end",clave)     
    inicio(t) 
    
def inicio(n):
    global t
    t=n
    if t=="0":
       t="0" 
       etiqueta.after(100,star)
    elif t=="1":
       t="1"       
       
ventana=Tk()
ventana.title("Password Generator")
ventana.geometry("600x200")
ventana.config(bg="black")

etiqueta=Label(ventana,text="Password:",bg="black",fg="white")
etiqueta.place(x=100,y=5,width=70,height=30)

texto=Entry(ventana,bg="black",fg="white",justify="center")
texto.place(x=180,y=10,width=300,height=20)

t=""

boton1=Button(text="Generar",bg="black",fg="white",command=partial(inicio,"0"))
boton1.place(x=200,y=50)

boton2=Button(text="Detener",bg="black",fg="white",command=partial(inicio,"1"))
boton2.place(x=300,y=50)

ventana.mainloop()</code></pre></div><p>&nbsp;y les dejo una foto como ejemplo</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgx4h5Gx0R-iS8QGeSh1MQXG8ezoo3gCo5EHFsw_3Y8ZIyws9s33sfRWT2SgvfSMc3BvPkFjWnXvw3eUHgJPsFIPz6NES8ypyCLaaWq2LXJIkN4nmXQqSS4v_mdjT3nbNhQSr9caHhgI-AKWj_hyYPgolFSQc5auj-1C4viLXi3F2agLU82cpHU46xNCvk/s593/ddd.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="245" data-original-width="593" height="264" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgx4h5Gx0R-iS8QGeSh1MQXG8ezoo3gCo5EHFsw_3Y8ZIyws9s33sfRWT2SgvfSMc3BvPkFjWnXvw3eUHgJPsFIPz6NES8ypyCLaaWq2LXJIkN4nmXQqSS4v_mdjT3nbNhQSr9caHhgI-AKWj_hyYPgolFSQc5auj-1C4viLXi3F2agLU82cpHU46xNCvk/w640-h264/ddd.png" width="640" /></a></div><br /><p><br /></p><p>bueno eso es todo saludos y espero les guste Flamer</p><p><br /></p>