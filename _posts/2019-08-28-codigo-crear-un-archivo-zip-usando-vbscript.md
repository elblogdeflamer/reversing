---
layout: post
title: "Codigo Crear Un Archivo Zip Usando VBScript"
date: 2019-08-28
---

Hola amigos aquí les dejare el código que utilice en el vídeo para crear un archivo zip usando puro código vbscript.<br />
<br />
otra como yo tengo windows 10 al parecer solo me funciona en el escritorio, ya lo intente dentro de carpetas y me marca error, desconozco que sera bueno si alguno tiene la solución que la comparta<br />
<br />
<br />
<br />
<span style="color: blue;">.......:::::CODIGO:::::.......</span><br />
<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">dim fso,app,nombre,file,ruta,pross

set fso   = createobject("scripting.filesystemobject")
set app   = createobject("shell.application")
set shell = createobject("wscript.shell")

nombre = inputbox("Nombre del archivo ZIP","Nombrar") &amp; ".zip"

set pross = shell.exec("mshta.exe ""about:&lt;input type='file' id='file'&gt;&lt;script language=""vbscript""&gt;file.click():createobject(""scripting.filesystemobject"").getstandardstream(1).writeline(file.value):close()&lt;/script&gt;""")

ruta = pross.stdout.readline

set file = fso.createtextfile(nombre)
file.write("PK" &amp; chr(5) &amp; chr(6) &amp; string(18,chr(0)))
file.close

app.namespace(nombre).copyhere ruta

wscript.sleep 2000

msgbox "Archivo comprimido con Exito",0,"Terminamos"

</code></pre></div>
<br />
<br />
<br />
<br />
creo que ya se saben el prosedimiento, solo lo copean lo pegan en el bloc de notas y lo aguardan con la extencion .vbs<br />
<br />
<br />
bueno saludos Flamer<br />
<br />
<br />
<br />
<br />
<br />
<br />