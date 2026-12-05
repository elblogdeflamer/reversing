---
layout: post
title: "Trabajar Con Archivos Binarios en Python 3"
date: 2016-11-22
tags: ["2016"]
---





En este tutorial explicare como manejar archivos binarios en python 3, aclaro soy nuevo en python así que les enseñare un poco de lo que se.<br />
<br />
Primera mente si no lo tienen instalado python pueden ver mi publicación anterior donde enseño no solo a descargarlo sino a configurarlo con el notepad++:<br />
<br />
<a href="http://elblogdeflamer.blogspot.mx/2016/11/instalando-python-3-y-configurarlo-con.html">http://elblogdeflamer.blogspot.mx/2016/11/instalando-python-3-y-configurarlo-con.html</a><br />
<br />
Primero daré una explicación breve de algunos comando que usare para manejar archivos.<br />
<br />
<b>Open</b>&nbsp;este comando se utiliza para abrir un archivo, ya sea para escribir en el o para leer el contenido de este.<br />
El camando open lleva 2 parámetros, la ruta del archivo a abrir(no creo que tenga que explicar mucho en este) y el modo de apertura ejemplo:<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="py">file = open("ruta","modo_de_apertura")

</code></pre></div>
<br />
Los diferentes modos de apertura son estos:<br />
<br />
<table class="table table-bordered table-striped" style="background-color: white; border-collapse: collapse; border-spacing: 0px; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; color: #333333; font-family: &quot;Helvetica Neue&quot;, Helvetica, Arial, sans-serif; font-size: 14px; margin-bottom: 20px; max-width: 100%; width: 845px;"><thead style="box-sizing: border-box;">
<tr style="box-sizing: border-box;"><th style="border-bottom-color: rgb(221, 221, 221); border-bottom-style: solid; border-image: initial; border-left-color: rgb(221, 221, 221); border-left-style: solid; border-right-color: rgb(221, 221, 221); border-right-style: solid; border-top-color: initial; border-top-style: initial; border-width: 0px 1px 2px; box-sizing: border-box; line-height: 1.42857; padding: 8px; text-align: left; vertical-align: bottom;">Modos</th><th style="border-bottom-color: rgb(221, 221, 221); border-bottom-style: solid; border-image: initial; border-left-color: rgb(221, 221, 221); border-left-style: solid; border-right-color: rgb(221, 221, 221); border-right-style: solid; border-top-color: initial; border-top-style: initial; border-width: 0px 1px 2px; box-sizing: border-box; line-height: 1.42857; padding: 8px; text-align: left; vertical-align: bottom;">Descripción</th></tr>
</thead><tbody style="box-sizing: border-box;">
<tr style="box-sizing: border-box;"><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">r</td><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo de sólo lectura.<br />
El puntero del archivo se coloca en el principio &nbsp;del archivo.<br />
Este es el modo predeterminado.</td></tr>
<tr style="box-sizing: border-box;"><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">rb</td><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo de sólo lectura en formato binario.</td></tr>
<tr style="box-sizing: border-box;"><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">r+</td><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo para lectura y escritura.<br />
El puntero del archivo estará en el principio del archivo.</td></tr>
<tr style="box-sizing: border-box;"><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">rb+</td><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo para la lectura y la escritura en formato binario.<br />
&nbsp;El puntero del archivo estará en el principio del archivo.</td></tr>
<tr style="box-sizing: border-box;"><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">w</td><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo para escribir solamente.<br />
Sobrescribe el archivo si el archivo existe.<br />
Si el archivo no existe, se crea un nuevo archivo para escritura.</td></tr>
<tr style="box-sizing: border-box;"><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">wb</td><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo para escribir sólo en formato binario.<br />
Sobrescribe el archivo si el archivo existe.<br />
Si el archivo no existe, se crea un nuevo archivo para escritura.</td></tr>
<tr style="box-sizing: border-box;"><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">w+</td><td style="background-color: white; border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un fichero para escritura y lectura.<br />
Sobrescribe el archivo existente si existe el archivo.<br />
Si el archivo no existe, se crea un nuevo archivo para la lectura y la escritura.</td></tr>
<tr style="box-sizing: border-box;"><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">wb+</td><td style="border: 1px solid rgb(221, 221, 221); box-sizing: border-box; line-height: 1.42857; padding: 8px; vertical-align: top;">Abre un archivo, tanto para la escritura y la lectura en formato binario.<br />
Sobrescribe el archivo existente si existe el archivo.<br />
Si el archivo no existe, se crea un nuevo archivo para la lectura y la escritura.</td></tr>
</tbody></table>
<br />
<b>Read</b> este comando se utiliza para leer el contenido del archivo abierto en modo lectura<br />
<br />
<b>Write</b> se utiliza para escribir dentro del archivo abierto en modo escritura<br />
<br />
<br />
Para este tutorial usare mi crackme 7 que lo pueden descargar de mi lista de crackmes aquí:<br />
<a href="http://elblogdeflamer.blogspot.mx/p/mis-cackmes.html">http://elblogdeflamer.blogspot.mx/p/mis-cackmes.html</a><br />
<br />
<br />
como verán en la siguiente imagen, en mi crackme7 se necesita parchar el botón<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxuMEBQvpE0eTX-ggULRvKXRgBnLMGq3QEXkH04fdwcPyNYcHZNb_ciw9s1wwyAQA1t4OMSTtyqIEbK0a-DXXkO17qJSvh9RbzKVtX-sZvenP0w-ANK_Okm-WJTDH249WpImtXb57QIzg/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxuMEBQvpE0eTX-ggULRvKXRgBnLMGq3QEXkH04fdwcPyNYcHZNb_ciw9s1wwyAQA1t4OMSTtyqIEbK0a-DXXkO17qJSvh9RbzKVtX-sZvenP0w-ANK_Okm-WJTDH249WpImtXb57QIzg/s1600/Sin+t%25C3%25ADtulo.png" /></a></div>
<br />
<br />
Así que crearemos un programa en python que active el botón.<br />
<br />
Nota: No mostrare el proceso en el ollydbg para activar el botón para no hacer el tema mas largo, solo les mostrare las posiciones de memoria que hay que modificar con el programa<br />
<br />
Para obtener la posición de memoria compare el archivo original con el archivo crackeado con un editor hexadecimal como se muestra en la imagen<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg4QawAMRQ9G9MbJnmX0Ulk0JPR5mRlbkRhOPM1LUwMRVFEE084oiTOuTYQXzk747AjFOHyNe_NESe75W0JpWRCOeLVj4kFo3ITciYZQB_NkyLlT_c-dwU9hF-LJrVaZyObhgQIWJCenQM/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="320" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg4QawAMRQ9G9MbJnmX0Ulk0JPR5mRlbkRhOPM1LUwMRVFEE084oiTOuTYQXzk747AjFOHyNe_NESe75W0JpWRCOeLVj4kFo3ITciYZQB_NkyLlT_c-dwU9hF-LJrVaZyObhgQIWJCenQM/s320/Sin+t%25C3%25ADtulo.png" width="294" /></a></div>
<br />
Nota: el editor que use lo pueden descargar desde aquí:<br />
<a href="https://mh-nexus.de/en/hxd/">https://mh-nexus.de/en/hxd/</a><br />
<br />
<br />
Y como ven en la imagen solo tenemos que cambiar el "53" por el "56", así que abriremos el notepad++ y tecleamos el siguiente código<br />
<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="py">import binascii   # importamos el modulo binascii

archivo = open('C:/Users/Flamer/Desktop/crackme7.exe','rb') # abrimos el archivo crackme7.exe
byte = archivo.read()  # Leemos todos los bytes del archivo
archivo.close  # Cerramos el archivo

w = binascii.unhexlify('56') # Convertimos el valor 56 que es string a binario con el comando unhexlify

code = byte[0:9142] + w + byte[9143:len(byte)]  # insetartamos el byte anterior(el 56 convertido a byte) en la variable code

file = open('C:/Users/Flamer/Desktop/crackme7.exe','wb')  # abrimos el archivo crackme7.exe
file.write(code) # Escribimos los bytes anteriores
file.close  # Cerramos el archivo

print ("terminamos")  # Mensaje de terminamos

</code></pre></div>
<br />
OJO: Ustedes cambian la ruta del archivo<br />
<br />
Ya que tenemos el código lo aguardan con el formato ".py", yo lo nombre "activa_boton.py" y al ejecutarlo les parchara el archivo crackme7.exe activando el boton.<br />
<br />
<br />
Ahora les mostrare otro código donde leeremos todos los bytes del archivo crackme7.exe y obtendremos su valor ascii para después separarlos con dos guiones.<br />
<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="py">import binascii # importamos el modulo binascii

archivo = open('C:/Users/Flamer/Desktop/crackme7.exe','rb') #abrimos el archivo crackme7

byte = archivo.read() #leemos todos los bytes
code = binascii.hexlify(byte) # transformamos los bytes a valores hexadecimal en formato string

c = "" # inicializamos la variable c
largo = len(code) # obtenemos la longitud de la varible code

for x in range(0,largo,2): # ciclo for donde la variable x inicia en 0 e incrementara de 2 en 2 y termina en el valor que contenga la variable largo
    c = c + (str(int(code[x:x+2],16))) + "--" # obtiene el valor ascii de cada bit y lo concatena en la variable c, junto con los guiones
archivo = open('C:/Users/Flamer/Desktop/coder.txt','w') # crea el archivo coder.txt
archivo.write(c) # escribe el contenido de la variable c en el archivo coder.txt
archivo.close # cierra el archivo 
print ("terminamos") # mensaje de fin

</code></pre></div>
<br />
Ahora después pasamos a aguardar el código, yo lo aguarde con el nombre de "Leer_code.py" y al ejecutarlo me crea el archivo "coder.txt" con el siguiente contenido<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-veo2tNOjLpKHkwTOmKUI7MK1ecVsg-MiIRmyuNe84os8FfT9bzQ2LCQHY_E4zEuW2UtFq8MUKk4Srq5KI3cdjK43aMIXx25Zv0Ws1gG3z_hTzGGlwJyzgM9nu-1I3u_8BtIefaOMesg/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="156" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-veo2tNOjLpKHkwTOmKUI7MK1ecVsg-MiIRmyuNe84os8FfT9bzQ2LCQHY_E4zEuW2UtFq8MUKk4Srq5KI3cdjK43aMIXx25Zv0Ws1gG3z_hTzGGlwJyzgM9nu-1I3u_8BtIefaOMesg/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<br />
<br />
bueno saludos Flamer y eso es todo<br />
<br />
<br />