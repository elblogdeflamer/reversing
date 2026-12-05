---
layout: post
title: "Limpiar La carpeta De Archivos Temporales desde VBScript"
date: 2025-08-19
---

<p>Hola amigos hoy veremos un simple codigo en Vbscript para limpiar la carpeta de archivos temporales</p><p>bueno primero pasamos a declarar las variables a usar pero primero como forzar a declararlas todas la variables y como omitir todos los errores</p><p><span style="color: #2b00fe;">option explicit </span><span style="color: #6aa84f;">'para forzar a que se declaren todas las variables</span></p><p><span style="color: #2b00fe;">on error resume next</span><span style="color: #6aa84f;"> '&nbsp;para que omita todos los errores por si alguna carpeta o archivo no se puede eliminar que lo omita</span></p><p><span style="color: #2b00fe;">dim tempo,fso,car,ar </span><span style="color: #6aa84f;">'aqui estan las variables a usar</span></p><p>bueno ahora creamos el objecto FileSystemObject y tambien mandamos obtener la ruta de la carpeta temporal</p><p><span style="color: #2b00fe;">set fso=CreateObject("Scripting.FileSystemObject") </span><span style="color: #6aa84f;">'crea el objecto FileSystemObject</span></p><p><span style="color: #2b00fe;">set tempo=fso.GetSpecialFolder(2) </span><span style="color: #6aa84f;">'obtiene la ruta de los archivos temporales</span></p><p>ahora crearemos los dos ciclos para borrar los archivos y carpetas</p><p><span style="color: #2b00fe;">for Each car in tempo.SubFolders </span><span style="color: #6aa84f;">' for que obtiene todas las subcarpetas</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;fso.DeleteFolder car.path,True&nbsp; </span><span style="color: #6aa84f;">'borra carpeta por carpeta obtenida</span></p><p><span style="color: #2b00fe;">next </span><span style="color: #6aa84f;">' fin del ciclo</span></p><p><span style="color: #2b00fe;">for Each ar in tempo.Files&nbsp; </span><span style="color: #6aa84f;">'obtiene archivo por archivo</span></p><p><span style="color: #2b00fe;">&nbsp; &nbsp;fso.DeleteFile ar.path,true&nbsp; </span><span style="color: #6aa84f;">&nbsp;'borra cada archivo obtenido</span></p><p><span style="color: #2b00fe;">next&nbsp; </span><span style="color: #6aa84f;">'fin del ciclo</span></p><p>por ultimo mostramos un mensaje al usuario con el comando msgbox</p><p><span style="color: #2b00fe;">msgbox "Limpiesa Completa"</span>&nbsp;<span style="color: #6aa84f;"> 'muestra un mensaje de que la limpiesa a sido completa</span></p><p>aqui el codigo completo</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
on error resume next

dim tempo,fso,car,ar
set fso=CreateObject("Scripting.FileSystemObject")
set tempo=fso.GetSpecialFolder(2)

for Each car in tempo.SubFolders
   fso.DeleteFolder car.path,True
next

for Each ar in tempo.Files
   fso.DeleteFile ar.path,true
next

msgbox "Limpiesa Completa"
</code></pre></div>



<p></p><p>bueno espero les guste y les sirva a alguien saludos Flamer</p><p>Nota si quieren probar el codigo solo copean y pegan en el bloc de notas y aguardan con el nombre que quieran pero con la extencion .vbs</p><p><br /></p>