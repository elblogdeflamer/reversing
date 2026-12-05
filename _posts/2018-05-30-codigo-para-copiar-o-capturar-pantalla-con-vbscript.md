---
layout: post
title: "Codigo Para Copiar o Capturar Pantalla Con Vbscript"
date: 2018-05-30
tags: ["2018"]
---


Ahora vengo con algo nuevo algo que creía que no se podía y que mucho creo que pensaban lo mismo, pero de tanto buscar y buscar por fin di con el clavo.<br />
<div>
<br /></div>
<div>
Se trata de copiar o capturar la pantalla de nuestro escritorio utilizando vbscript cosa que creía imposible, para después aguardarla en un archivo de word.</div>
<div>
<br /></div>
<div>
Sin mas que decir les dejare el código y al final el link de mi vídeo donde demuestro el uso de el.</div>
<div><br /></div><div><br /></div><div>




<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">option explicit
dim excel,word,doc   ''declaramos las variables

set excel=createobject("excel.application")  '' creamos el objecto excel
set word=createobject("word.application")    ''creamos el objecto word

excel.Application.SendKeys ("%{1068}") ''se pulsa la tecla para capturar pantalla y se copea al porta papeles
msgbox "pantalla capturada"  '' mensaje de pantalla capturada

Set doc = word.Documents.Add() '' se crea el documento de word
word.Selection.Paste  '' pega lo que se encuentra en el porta papeles
doc.saveas "C:\Users\Flamer\Desktop\img.doc" '' guarda el documento de word creado
word.quit '' cierra el objecto word
</code></pre></div>










</div><div><br /></div><div><br /></div><div><br /></div><div><div>
Link de mi vídeo:&nbsp;<a href="https://www.youtube.com/watch?v=Ho4lJgV6ugA">https://www.youtube.com/watch?v=Ho4lJgV6ugA</a><br />
<br /></div>
<div>
Saludos Flamer y creo que vbscript cada día me sorprende mas</div>
</div>
