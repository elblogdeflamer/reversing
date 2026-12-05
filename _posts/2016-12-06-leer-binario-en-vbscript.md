---
layout: post
title: "Leer Binario En VBScript"
date: 2016-12-06
tags: ["2016"]
---



Hoy vamos a ver como leer los archivos binarios en vbscript, yo al principio creía que no se podía leer binario en este lenguaje y ase poco creando el ransomware(el cual no es la gran cosa pero aveces me gusta matar el tiempo programando cualquier cosa) tuve la necesidad de leer binario, así que en una búsqueda de 5 minutos encontré esta web:<br />
<br />
<a href="http://www.gatodev.com/index.php?qa=225695&amp;qa_1=leer-y-escribir-archivos-binarios-en-vbscript">http://www.gatodev.com/index.php?qa=225695&amp;qa_1=leer-y-escribir-archivos-binarios-en-vbscript</a><br />
<br />
El cual contenía este código:<br />
<br />
NOTA: lo pondré por si algún día la pagina borra el tema, se cae o algo por el estilo solo para tener un respaldo.<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">Function readBinary(path)
Dim a
Dim fso
Dim file
Dim i
Dim ts
Set fso = CreateObject("Scripting.FileSystemObject")
Set file = fso.getFile(path)
If isNull(file) Then
    MsgBox("File not found: " &amp; path)
    Exit Function
End If
Set ts = file.OpenAsTextStream()
a = makeArray(file.size)
i = 0
' Do not replace the following block by readBinary = by ts.readAll(), it would result in broken output, because that method is not intended for binary data' 
While Not ts.atEndOfStream
    a(i) = ts.read(1)
i = i + 1
Wend
ts.close
readBinary = Join(a,"")
End Function

Sub writeBinary(bstr, path) Dim fso Dim ts Set fso = CreateObject("Scripting.FileSystemObject") On Error Resume Next Set ts = fso.createTextFile(path) If Err.number &lt;&gt; 0 Then MsgBox(Err.message) Exit Sub End If On Error GoTo 0 ts.Write(bstr) ts.Close End Sub

Function makeArray(n) ' Small utility function Dim s s = Space(n) makeArray = Split(s," ") End Function 
</code></pre></div>
<br />
<br />
Viendo el código de esa web me base para crear el mio, que es casi igual pero con unas modificaciones.<br />
Así que para practicar tomaremos mi crackme, el numero 7 que lo encontraran aquí:<br />
<br />
<a href="http://elblogdeflamer.blogspot.mx/p/mis-cackmes.html">http://elblogdeflamer.blogspot.mx/p/mis-cackmes.html</a><br />
<br />
<br />
Tratare de explicar todo el código con clama.<br />
Así que primeramente empecemos declarando todas las variables que usaremos<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">option explicit
Dim x,objsystem,file,i,f,largo
</code></pre></div>
<br />
<br />
Ahora creamos un objecto FileSystemObject y lo representaremos con la variable objsystem<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">Set objsystem = CreateObject("Scripting.FileSystemObject")
</code></pre></div>
<br />
Luego creamos una referencia al archivo que vamos a leer, que en este caso es el "crackme7.exe" y lo representaremos con la variable file.<br />
OJO donde dice "crackme7.exe" es la ruta del archivo yo lo pongo así por que estoy trabajando en la misma carpeta.<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">Set file = objsystem.getFile("Crackme7.exe") 
</code></pre></div>
<br />
Después de esto inicializamos la variable largo, con el valor del tamaño del archivo en bytes<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">largo=file.size 
</code></pre></div>
<div>
<br /></div>
<br />
Ya que tenemos enlazado al archivo que esta representado con la variable file, trataremos de abrirlo con el comando&nbsp;OpenAsTextStream así.<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">Set f = file.OpenAsTextStream()  
</code></pre></div>
<div>
<br /></div>
Después usaremos el comando Redim para crear un array el cual llamaremos bytes con el tamaño de el archivo, el cual esta representado con la variable largo<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">redim bytes(largo)  
</code></pre></div>
<div>
<br /></div>
Ahora para leer los bytes del archivo crearemos un ciclo for, el cual leerá byte por byte del archivo y los almacenara en el array llamado bytes<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">for i=0 to largo - 1
   bytes(i)=f.read(1)
next  
</code></pre></div>
<div>
<br /></div>
y para cerrar el archivo usamos el comando close<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">f.close   
</code></pre></div>
<div>
<br /></div>
Ya que leímos todos los bytes del archivo crearemos un archivo llamado "dump.txt" con el comando CreateTextFile, para almacenar los datos que leímos y el archivo creado lo representaremos con la variable file.<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">set file = objsystem.createtextfile("dump.txt")    
</code></pre></div>
<div>
<br /></div>
Ya que no podemos almacenar los datos de forma binaria, los convertiremos a su valor ascii y los separaremos con 2 guiones<br />
<br />
Para eso crearemos un ciclo for para recorrer el array donde se encuentran los datos y de paso escribiremos los nuevos datos con el comando Write<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">for x = 0 to i - 1
   file.write(asc(bytes(x)) &amp; "--")
next   
</code></pre></div>
<div>
<br /></div>
Y por ultimo cerramos el archivo con el comando close<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">file.close    
</code></pre></div>
<div>
<br /></div>
<br />
Aquí el código completo<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">option explicit
Dim x,objsystem,file,i,f,largo  

Set objsystem = CreateObject("Scripting.FileSystemObject") 

Set file = objsystem.getFile("Crackme7.exe")  

largo=file.size 

Set f = file.OpenAsTextStream()  

redim bytes(largo)

for i=0 to largo - 1
   bytes(i)=f.read(1)
next 

f.close 

set file = objsystem.createtextfile("dump.txt") 

for x = 0 to i - 1
   file.write(asc(bytes(x)) &amp; "--")
next

file.close    
</code></pre></div>
<div>
<br /></div>
<br />
<br />
Bueno creo que eso es todo por hoy saludos flamer<br />
<br />
<br />