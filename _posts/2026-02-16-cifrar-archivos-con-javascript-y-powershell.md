---
layout: post
title: "Cifrar Archivos con JavaScript y PowerShell"
date: 2026-02-16
---

<p>Hola amigos hoy vengo con un cifrador sencillo, les digo sencillo por que solo utiliza un xor nada mas y creo que es revertible en fin....pero ustedes pueden crear un cifrado mas complicado yo solo muestro uno secillo para este tema, ya que no soy experto en powershell.</p><p>bueno empesemos este cifrador cifra archivos texto y binarios este es.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjNEGYk3GnudmfwDGZt3V4gwiW0fLBTI_9X0EPfYjewXnI6HQLDet7noeIsE4RAcPT8Of2UQmO50Is0hSIUBw5DSxyLPl8P1Sl2ol24n8WBvOpK_WBZ3_YaMZVZGhVkNiL1inmXF-kcABhSOWSQ5UhQVCjMKfy5iOQgk7xUKQqv1R1pcjBx5kySfNdghTg/s1130/Captura%20de%20pantalla%202026-02-16%20130557.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="341" data-original-width="1130" height="194" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjNEGYk3GnudmfwDGZt3V4gwiW0fLBTI_9X0EPfYjewXnI6HQLDet7noeIsE4RAcPT8Of2UQmO50Is0hSIUBw5DSxyLPl8P1Sl2ol24n8WBvOpK_WBZ3_YaMZVZGhVkNiL1inmXF-kcABhSOWSQ5UhQVCjMKfy5iOQgk7xUKQqv1R1pcjBx5kySfNdghTg/w640-h194/Captura%20de%20pantalla%202026-02-16%20130557.png" width="640" /></a></div><br /><p>si se que hay formas de cifrar archivos en powershell pero quise crear uno por mi cuenta para el blog y que seden una idea de como funcionan los cifradores y como manipular los archivos binarios y si lo hice sencillo en fin.... por otro lado quise verificar tambien que se puede estar utilizando comandos powershell desde javascript y vbscript, ya que para ejecutar archivos .ps1 se necesitan permisos seguimos.</p><p>este es el codigo completo en powershell separado linea por linea para que no se confundan</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">$Ruta = ruta
$Password = pass

# ===== Generar MD5 de la contraseña =====
$md5 = [System.Security.Cryptography.MD5]::Create()
$passBytes = [System.Text.Encoding]::UTF8.GetBytes($Password)
$hashBytes = $md5.ComputeHash($passBytes)

# ===== Leer archivo en binario =====
$fileBytes = [System.IO.File]::ReadAllBytes($Ruta)

# ===== Aplicar XOR =====
for ($i = 0; $i -lt $fileBytes.Length; $i++) {
    $fileBytes[$i] = $fileBytes[$i] -bxor $hashBytes[$i % 16]
}

# ===== Guardar archivo =====
[System.IO.File]::WriteAllBytes($Ruta, $fileBytes)
</code></pre></div>



<p></p><p>ese es el codigo en powershell pero lo uniremos en una sola cadena string para poderlo ejecutar en javascript, asi que les dejo el codigo en html y javascript</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Cifrador De Archivos&lt;/title&gt;
&lt;/head&gt;

&lt;body&gt;
&lt;marquee&gt;Cifrador De Archivos By Flamer&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Direccion Del Archivo:&lt;input type="file" id="archivo" size="100"&gt;&lt;br&gt;&lt;br&gt;
Password:&lt;input type="text" id="pass" size="50" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Aceptar" onclick="proceso()"&gt;
&lt;/center&gt;
&lt;script&gt;
function proceso()
{
   var shell=new ActiveXObject("wscript.shell");
   var ruta=document.getElementById("archivo").value;
   var pass=document.getElementById("pass").value;
   
   if ( /['"&amp;|]/.test(pass) )
   {
    alert("Contiene caracteres problemáticos");
   }
   else
   {
      shell.run("powershell $Ruta = '" + ruta + "';$Password = '" + pass + "'; \
      $md5 = [System.Security.Cryptography.MD5]::Create();$passBytes = [System.Text.Encoding]::UTF8.GetBytes($Password); \
      $hashBytes = $md5.ComputeHash($passBytes);$fileBytes = [System.IO.File]::ReadAllBytes($Ruta); \
      for ($i = 0; $i -lt $fileBytes.Length; $i++){$fileBytes[$i] = $fileBytes[$i] -bxor $hashBytes[$i % 16]}; \
      [System.IO.File]::WriteAllBytes($Ruta, $fileBytes)");
	  
	  alert("Proceso Terminado....");
   }
   
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>

<p></p><p>como ven creamos el archivo con la extencion .hta y su codigo en html que crea el boton y los campos de texto.</p><p>en el codigo creamos el objecto shell para poder ejecutar los comandos powershell con el metodo run para hacerlo unimos todo el codigo de powershell con ; y como todo va en una sola linea y quiero que se vea completo y no una linea larga y estensa le agregue un \ al final con un espacio despues del ;</p><p>bueno creo que no hay mas que agregar eso es todo saludos Flamer y ya use el codigo en un ejecutable y si funciona</p><p><br /></p>