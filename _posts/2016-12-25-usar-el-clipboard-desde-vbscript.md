---
layout: post
title: "Usar El ClipBoard Desde Vbscript"
date: 2016-12-25
tags: ["2016"]
---




En esta ocasión vengo a mostrarles como usar el clipboard en vbscript, pero para los que no saben que es clipboard se los digo es el porta papeles y para los que no entiendan a un que es, es la acción de copiar y pegar que usamos comúnmente en la computadora.<br />
<br />
Pero se preguntaran que aremos pues les enseñare a como leer el contenido de este usando el vbscript<br />
<br />
Primeramente declaramos variables<br />
<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim objclip,CopyText
</code></pre></div>






<br />
<br />
Después de esto crearemos el objecto "objclip" que es un objecto htmlfile<br />
<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">Set objclip  = CreateObject("htmlfile")
</code></pre></div>







<br /><br />
Ahora pasaremos a leer el contenido que se encuentra en el porta papeles<br />
<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">CopyText = objclip.ParentWindow.ClipboardData.GetData("text")
</code></pre></div>








<br /><br />
y por ultimo lo imprimimos con el comando msgbox así<br />
<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">MsgBox CopyText
</code></pre></div>







<br /><br />
El codigo completo seria este<br />
<br />

<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim objclip,CopyText
Set objclip  = CreateObject("htmlfile")
CopyText = objclip.ParentWindow.ClipboardData.GetData("text")
MsgBox CopyText
</code></pre></div>







<br /><br />
Ahora para borrar el contenido del porta papeles aremos otro programa, empezaremos declarando las variables<br />
<br /><div>
  
  
  
  <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim objshell
</code></pre></div>

  
  
  
  </div><div><br /></div><div>
Después creamos un objecto shell<br />

<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">set objshell = CreateObject("wscript.shell")
</code></pre></div>





<br /><br />
y por ultimo ejecutamos el símbolo del sistema con las siguientes lineas<br />
<br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">objshell.run "cmd /c echo off | clip"
</code></pre></div>







<br /><br />
<br />
El código completo seria así<br />
<br /><br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim objshell
set objshell = CreateObject("wscript.shell")
objshell.run "cmd /c echo off | clip"
</code></pre></div>




<br /><br /><br />
y al ejecutarlo eliminara todo lo que se encuentra en el porta papeles<br />
<br />
Pero se preguntaran para agregar algo en el porta papeles desde el programa o sea que sea programado en ves que lo halla hecho el usuario.<br />
<br />
Pues seria casi lo mismo que el anterior con la diferencia de que el "echo off" seria "echo loquesea"<br />
quedaría el código así.<br /><br />


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim objshell
set objshell = CreateObject("wscript.shell")
objshell.run "cmd /c echo loquesea | clip"
</code></pre></div>




<br />
<br />
Este código copiaría la palabra "loquesea" al porta papeles y estaría listo para usarse<br />
<br />
<br />
Bueno amigos eso es todo saludos Flamer y lo expuesto aquí esta intentado en windows 10 y hice uso del cmd por que el método &nbsp;"ClipboardData.ClearData" y "ClipboardData.SetData" no me funcionaron<br />
<br />
<br /></div>