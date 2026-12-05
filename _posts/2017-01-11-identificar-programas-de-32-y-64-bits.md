---
layout: post
title: "Identificar Programas De 32 y 64 bits"
date: 2017-01-11
tags: ["2017"]
---

Me encontrado por hay que muchos usuarios quieren saber si X programa es de 64 o de 32 bits, y eso es muy importante a la hora de reversear algún programa.<br />
<br />
Primeramente identificaremos un ejecutable sin usar ninguna herramienta, para este ejemplo copie el archivo "wscript.exe" el de 32 y de 64 bits al escritorio.<br />
<br />
Aclaro: yo estoy en windows 10 y me hice de las dos versiones por que windows 10 tiene soporte para las versiones de 32 bits y estos archivos son almacenados en el directorio:<br />
<br />
<b style="background-color: #f3f3f3;"><span style="color: #444444;">c:\windows\syswow64\&nbsp;&nbsp;</span></b><br />
<br />
Así que copie el de la ruta<br />
<br />
c:\windows\syswow64\wscript.exe &nbsp; &nbsp; 32 bits<br />
<br />
y<br />
<br />
c:\windows\system32\wscript.exe &nbsp; &nbsp; &nbsp; 64 bits<br />
<br />
Al de 32 lo llame "viejo.exe" y al de 64 lo llame "nuevo.exe"<br />
<br />
Ahora para identificarlos sin utilizar ningún programa lo are de la siguiente manera, solo ejecutare el de 32 bits ya que el de 64 bits no creo que tenga caso ya verán por que.<br />
<br />
Y después abriremos el administrador de tareas presionando&nbsp;<span style="background-color: white; color: #222222; font-family: &quot;arial&quot; , sans-serif; font-size: 16px;">CTRL</span><span style="background-color: white; color: #222222; font-family: &quot;arial&quot; , sans-serif; font-size: 16px;">+</span><span style="background-color: white; color: #222222; font-family: &quot;arial&quot; , sans-serif; font-size: 16px;">ALT</span><span style="background-color: white; color: #222222; font-family: &quot;arial&quot; , sans-serif; font-size: 16px;">+</span><span style="background-color: white; color: #222222; font-family: &quot;arial&quot; , sans-serif; font-size: 16px;">SUPR&nbsp;</span>o abrimos la ventanita de ejecutar y escribimos "taskmgr"<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjsE1GSfURyHUwhNUWfui8wuo3jcw-Cem04cdnTB9rJvGXuEp4I6cZzG-AVQbiZ5XVa9hPjHpbtlSfozhoRvgwJSV8UEwpU_c9ZV-SruSqfhabH98oub1CXwQTGjHAZua3_QO9UVR3UaTY/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="157" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjsE1GSfURyHUwhNUWfui8wuo3jcw-Cem04cdnTB9rJvGXuEp4I6cZzG-AVQbiZ5XVa9hPjHpbtlSfozhoRvgwJSV8UEwpU_c9ZV-SruSqfhabH98oub1CXwQTGjHAZua3_QO9UVR3UaTY/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
Y presionamos aceptar<br />
<br />
Ahora nos iremos ala pestaña procesos y en aplicaciones nos fijamos en esto<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgBxWAZ13Zb6coXTVxhc_iOUEpYNvzA5iY9qo73_pVr42RkCsc_ixIshzShJ2LsJTG9I3b4S4R-Xw-DlD-fmAG571T9zp7FFX6k24OZdNd3PluACfRYP7exVHtKwkul5wsjPYL6YqJBya8/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="91" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgBxWAZ13Zb6coXTVxhc_iOUEpYNvzA5iY9qo73_pVr42RkCsc_ixIshzShJ2LsJTG9I3b4S4R-Xw-DlD-fmAG571T9zp7FFX6k24OZdNd3PluACfRYP7exVHtKwkul5wsjPYL6YqJBya8/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<br />
El exe que llame viejo dirá 32 bits y a diferencia del nuevo que es el de 64 bits no dirá nada<br />
<br />
Ahora bien otra forma de identificarlos sera usando el RDG Detector, si no lo tienen pueden descargarlo desde aquí:&nbsp;<a href="http://www.rdgsoft.net/">http://www.rdgsoft.net/</a><br />
<br />
<br />
Para abrirlo con el solo daremos clic derecho sobre el y damos clic en<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDd1rM9z4KvZydbIZpqrCgNtffOXm5HexhATa65iB9KIyjGGbkiy3JAwxppMn84f5KqkhNto2HuSskuurI8QiioEwYj2nq64v41HUop6KLyvJT6K4Pj35umPFICziDEl38weI-4GzII78/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="131" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDd1rM9z4KvZydbIZpqrCgNtffOXm5HexhATa65iB9KIyjGGbkiy3JAwxppMn84f5KqkhNto2HuSskuurI8QiioEwYj2nq64v41HUop6KLyvJT6K4Pj35umPFICziDEl38weI-4GzII78/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
<br />
Y al escanearlo en la esquina superior derecha a parecerá la versión como en la imagen<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0bQPCA3DwxvEL2J7mpv2oq_8L6WPlo6nkKGKsB7gEvexu76iQaIlqo4RCOfdU_tjIeF17I9iGV1oR5B5_PQwLlKcxOMGMsYWmrf6nOJGDKYTTzYCfBturAGIE0ephEciKSowzr2tegIU/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="164" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0bQPCA3DwxvEL2J7mpv2oq_8L6WPlo6nkKGKsB7gEvexu76iQaIlqo4RCOfdU_tjIeF17I9iGV1oR5B5_PQwLlKcxOMGMsYWmrf6nOJGDKYTTzYCfBturAGIE0ephEciKSowzr2tegIU/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
<br />
Y en la captura de el viejo que es el de 32 bits dirá así<br />
<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDBqN4G0OOz6xXZ3J5d7wVpoDtMe9acoG1OmbzNW8r8DijxNR0Bux9MOP2CT23kLF7Kf-r3TfyEbW_E987TYBHgzvRzWUQRrSTaBcJapCXKjB8bKGMC27YmRi_qihCPs7ApEO1PatNASk/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="167" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDBqN4G0OOz6xXZ3J5d7wVpoDtMe9acoG1OmbzNW8r8DijxNR0Bux9MOP2CT23kLF7Kf-r3TfyEbW_E987TYBHgzvRzWUQRrSTaBcJapCXKjB8bKGMC27YmRi_qihCPs7ApEO1PatNASk/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
<br />
<br />
bueno saludos Flamer<br />
<br />
<br />