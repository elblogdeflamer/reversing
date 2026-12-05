---
layout: post
title: "Codificar Archivos Vbs a Vbe con La Herramienta Screnc.exe"
date: 2016-12-14
tags: ["2016"]
---






Hoy les traigo una herramienta llamada "screnc.exe" esta herramienta nos servirá para codificar nuestros archivos ".vbs" y serán convertidos en archivos ".vbe".<br />
<br />
Este programa anteriormente se encontraba en la pagina de microsoft pero acabo de darle una búsqueda y no logre encontrar nada, yo sinceramente no me acuerdo de donde lo conseguí ya que tengo tiempo con el así que lo subí a mediafire para compartirlo con ustedes.<br />
<br />
Aqui la descarga:&nbsp;<a href="http://www.mediafire.com/file/ddhnjzkr48j641b/screnc.exe">http://www.mediafire.com/file/ddhnjzkr48j641b/screnc.exe</a><br />
<br />
Ahora les enseñare como usarla, pero primeramente crearemos un archivo ".vbs" al cual llamaremos "Ejemplo.vbs" y el código que contendrá este archivo sera el siguiente.<br />
<br />
<br />
<pre class="brush:vb">msgbox "hola mundo soy toto",,"aviso de bienvenida"
</pre>
<br />
<br />
Ya que tenemos escrito lo anterior aguardamos los cambios y al ejecutarlo nos muestra el mensaje siguiente.<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh3h0P5a-KywU4-WvqDQ3rnAA-CTioPFqcCgO6NIsePbyLC4A2A-_haBee9QoB1Gn2Bd-5_Hxjt7byk4QA78adpQxTEeYSbRX4Qhy8dbZhp6dx5fS7KRnEAP8MDX9FWTDbftO7TntusWP8/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh3h0P5a-KywU4-WvqDQ3rnAA-CTioPFqcCgO6NIsePbyLC4A2A-_haBee9QoB1Gn2Bd-5_Hxjt7byk4QA78adpQxTEeYSbRX4Qhy8dbZhp6dx5fS7KRnEAP8MDX9FWTDbftO7TntusWP8/s1600/Sin+t%25C3%25ADtulo.png" /></a></div>
<br />
<br />
Después de esto nos iremos al símbolo del sistema o cmd como le quieran llamar.<br />
<br />
Para eso abrimos la ventana ejecutar, escribimos cmd y presionamos aceptar<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiHCEbVKik6dKHq1qop0Y9dqFGUqCaRD16On55UyjRGyZ5jOvxrsk4ACb8T5BPmOSqau74EC5YXpxlljnB80r0Q0orLXakv7PwQLKQoSGZH5Ebt_Em-Vjs6u4IwLnoMY4vCe13SYe_wzls/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="162" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiHCEbVKik6dKHq1qop0Y9dqFGUqCaRD16On55UyjRGyZ5jOvxrsk4ACb8T5BPmOSqau74EC5YXpxlljnB80r0Q0orLXakv7PwQLKQoSGZH5Ebt_Em-Vjs6u4IwLnoMY4vCe13SYe_wzls/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
En esta ventana nos moveremos hasta la carpeta donde se encuentre el archivo "screnc.exe" y el archivo "Ejemplo.vbs"con el comando "cd".<br />
<br />
Ya que se encuentren en dicha carpeta escribiremos lo siguiente.<br />
<br />
<br />
<i><span style="font-family: &quot;courier new&quot; , &quot;courier&quot; , monospace;">Screnc Ejemplo.vbs &nbsp;Salida.vbe</span></i><br />
<br />
<br />
<br />
Y verán que se crea el archivo "Salida.vbe" y al ejecutarlo no muestra el mismo mensaje y si lo abrimos con el notepad++ nos muestra lo siguiente.<br />
<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgtEjs7LYvJr6PI2520jXEHHS8DgRassE0VeHAfIBU7sq9KSsk7H32ZqeQ7J-0RKx8SR4tAHgLiPyPlZTVf6nGSk3bsMHmH5m5DEK3WfY56uUMQquhzD_buFSm77E5sA0v4pCn-kIl9mPo/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="51" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgtEjs7LYvJr6PI2520jXEHHS8DgRassE0VeHAfIBU7sq9KSsk7H32ZqeQ7J-0RKx8SR4tAHgLiPyPlZTVf6nGSk3bsMHmH5m5DEK3WfY56uUMQquhzD_buFSm77E5sA0v4pCn-kIl9mPo/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<br />
<br />
<br />
<br />
Ahora si quieren desencriptar el archivo "salida.vbe" pueden mirar un tema anterior que hice donde desencripto un archivo ".vbe" de un virus de macro:<br />
<br />
<a href="http://elblogdeflamer.blogspot.mx/2016/04/analizando-una-muestra-de-un-virus-de.html">http://elblogdeflamer.blogspot.mx/2016/04/analizando-una-muestra-de-un-virus-de.html</a><br />
<br />
<br />
bueno saludos Flamer y creo que eso es todo por hoy<br />
<br />
<br />