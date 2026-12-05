---
layout: post
title: "relog facil en python donde muestra fecha y hora actual"
date: 2025-04-02
---

<p>Hola hoy dejare un codigo donde te muestra la fecha y la hora de tu computadora en python, primero llamamos a las librerias a usar que son las siguientes</p><p><span style="color: #2b00fe;">from tkinter import ttk</span></p><p><span style="color: #2b00fe;">from tkinter import *</span></p><p><span style="color: #2b00fe;">import tkinter as tk</span></p><p><span style="color: #2b00fe;">import time</span></p><p>despues de esto definimos la funcion relog con las siguientes lineas</p><p><span style="color: #2b00fe;">def relog(): </span><span style="color: #6aa84f;">#funcion relog</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; fecha=time.strftime("La fecha es: %D \n\n La Hora es:%H:%M:%S") </span><span style="color: #6aa84f;">#obtenemos fecha y hora del sistema con el metodo time.strtime</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; etiqueta.config(text=fecha) </span><span style="color: #6aa84f;">#le pasamos la fecha y la hora a la etiqueta para que sea mostrada</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp; etiqueta.after(200,relog) </span><span style="color: #6aa84f;">#manda llamar a la funcion relog cada 200 milisegundos con el metodo after</span></p><p>ahora teclemos el codigo para crear la ventana, su titulo y las dimenciones ancho y alto</p><p><span style="color: #2b00fe;">ventana=Tk() </span><span style="color: #6aa84f;">#creamos la ventana</span></p><p><span style="color: #2b00fe;">ventana.title("Horario") </span><span style="color: #6aa84f;"># titulo de la ventana</span></p><p><span style="color: #2b00fe;">ventana.geometry("400x400") </span><span style="color: #6aa84f;">#dimenciones de la ventana</span></p><p>despues de esto pasaremos a crear el boton el cual al ser precionado mostrara la fecha y la hora</p><p><span style="color: #2b00fe;">boton=ttk.Button(text="Mostrar fecha y hora",command=relog) </span><span style="color: #6aa84f;">#crea el boton con el texto "Mostrar fecha y hora" y con el metodo command manda llamar a la funcion relog</span></p><p><span style="color: #2b00fe;">boton.place(x=130,y=100)</span><span style="color: #6aa84f;"> #ponemos el boton en las cordenadas 130 y 100 del formulario</span></p><p>nos falta crear la etiqueta o el label donde se mostrara la fecha y la hora asi que pasamos a crearla con las siguientes lineas</p><p><span style="color: #2b00fe;">etiqueta=Label(ventana,text="")</span></p><p><span style="color: #2b00fe;">etiqueta.pack()</span></p><p>y por ultimo ponemos mainloop() para que se muestre la ventana que creamos anteriormente</p><p><span style="color: #2b00fe;">ventana.mainloop()&nbsp;</span></p><p>bueno aqui les dejo el codigo completo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">from tkinter import ttk
from tkinter import *
import tkinter as tk
import time

def relog():
    fecha=time.strftime("La fecha es: %D \n\n La Hora es:%H:%M:%S")
    etiqueta.config(text=fecha)
    etiqueta.after(200,relog)

ventana=Tk()
ventana.title("Horario")
ventana.geometry("400x400")

boton=ttk.Button(text="Mostrar fecha y hora",command=relog)
boton.place(x=130,y=100)

etiqueta=Label(ventana,text="")
etiqueta.pack()


ventana.mainloop()
</code></pre></div>








<p></p><p><br /></p><p>bueno ahora una imagen del programa al ejecutarlo</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhAraB4ZPNL8Jde78ik4XeGoVyAqyE56tSWVoZ8nWhYiohhTtx2tp_A15TPE5mnMtPxNAiSwJwL2-YBAKH_Y8ywmi1blN4oSMEV8CJu-dyOnT5YeXV6U136K-NfM8GobDNTIBMx9exJoxlBmuqH59LnC-3V6iq19RnnA9y2udaSB8y6y39bPiNbCo9RzwU/s436/ddd.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="436" data-original-width="410" height="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhAraB4ZPNL8Jde78ik4XeGoVyAqyE56tSWVoZ8nWhYiohhTtx2tp_A15TPE5mnMtPxNAiSwJwL2-YBAKH_Y8ywmi1blN4oSMEV8CJu-dyOnT5YeXV6U136K-NfM8GobDNTIBMx9exJoxlBmuqH59LnC-3V6iq19RnnA9y2udaSB8y6y39bPiNbCo9RzwU/w376-h400/ddd.png" width="376" /></a></div><br /><p>creo que eso es todo espero les halla gustado y sea de su agrado saludos Flamer</p><p><br /></p>