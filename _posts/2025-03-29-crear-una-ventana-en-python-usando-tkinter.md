---
layout: post
title: "Crear una ventana en python usando tkinter"
date: 2025-03-29
---

<p>Hola hoy crearemos una ventana simple usando python, con un simple boton que nos arrojara lo escrito en un cuadro de texto, bueno primero importamos o llamamos a las librerias a usar son las siguientes</p><p><span style="color: #2b00fe;">from tkinter import ttk,messagebox</span></p><p><span style="color: #2b00fe;">from tkinter import *</span></p><p><span style="color: #2b00fe;">import tkinter as tk</span></p><p>ya que mandamos llamar a las librerias creamos una funcion llamada mensaje esta</p><p><span style="color: #2b00fe;">def mensaje():</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;messagebox.showinfo(message=texto.get("1.0", "end-1c"),title="aviso")</span></p><p>esta cuando se ejecuta manda como mensaje lo que se encuentra escrito en el campo de texto...</p><p>otra cosa <span style="color: red;">texto.get("1.0", "end-1c")</span> lee desde el primer caracter del cuadro de texto hasta el ultimo,luego creamos la ventana y le ponemos el titulo y dimenciones</p><p><span style="color: #2b00fe;">ventana=Tk()</span></p><p><span style="color: #2b00fe;">ventana.title("Hola mundo hacker")</span></p><p><span style="color: #2b00fe;">ventana.geometry("400x400")</span></p><p>despues en la siguiente linea creamos el cuadro de texto y sus dimenciones alto y ancho</p><p><span style="color: #2b00fe;">texto=Text(ventana,width=30,height=3)</span></p><p>ya creado el cuadro de texto pasamos a crear el boton que mandara a ejecutar la funcion mensaje&nbsp;&nbsp;</p><p><span style="color: #2b00fe;">boton=ttk.Button(text="Mostrar",command=mensaje)</span></p><p><span style="color: #2b00fe;">boton.place(x=50,y=50)</span></p><p>con el metodo <span style="color: red;">text </span>se mostrara el texto del boton y con el metodo <span style="color: red;">command </span>ejecutara la funcion y en place se asignan el alto y ancho de este</p><p>por ultimo usamos los metodos <span style="color: red;">pack()</span> para crear el cuadro de texto dentro de la ventana y <span style="color: red;">mainloop()</span> para crear o mostrar la ventana&nbsp;</p><p><span style="color: #2b00fe;">texto.pack()</span></p><p><span style="color: #2b00fe;">ventana.mainloop()</span></p><p>bueno aqui el codigo completo</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">from tkinter import ttk,messagebox
from tkinter import *
import tkinter as tk

def mensaje():
   messagebox.showinfo(message=texto.get("1.0", "end-1c"),title="aviso")

ventana=Tk()
ventana.title("Hola mundo hacker")
ventana.geometry("400x400")

texto=Text(ventana,width=30,height=3)

boton=ttk.Button(text="Mostrar",command=mensaje)
boton.place(x=50,y=50)

texto.pack()
ventana.mainloop()
</code></pre></div>



<p></p><p>al ejecutarlo nos muestra lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyGYnGb4epbs2oH7qwrQYmS_bZX6sDYdv06BU1zOFfUMAX5VunrvSY1l5Ba9awD-86MO_d0q0WDQk4DfRjZzpz1tOuo4UBmS0oe63SjJXiwXZk8zZSjOFAzf95OykpwaJaGmzgIrl4z2M3GfjfA1rMbfLC56lEFUXnE80AIjWrxRmvsBsLWYLtwPMN6dI/s927/ddd.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="525" data-original-width="927" height="362" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyGYnGb4epbs2oH7qwrQYmS_bZX6sDYdv06BU1zOFfUMAX5VunrvSY1l5Ba9awD-86MO_d0q0WDQk4DfRjZzpz1tOuo4UBmS0oe63SjJXiwXZk8zZSjOFAzf95OykpwaJaGmzgIrl4z2M3GfjfA1rMbfLC56lEFUXnE80AIjWrxRmvsBsLWYLtwPMN6dI/w640-h362/ddd.png" width="640" /></a></div><br /><p><br /></p><p>bueno espero les guste y sepan que soy principiante en python y en los demas lenguajes saludos Flamer</p><p><br /></p>