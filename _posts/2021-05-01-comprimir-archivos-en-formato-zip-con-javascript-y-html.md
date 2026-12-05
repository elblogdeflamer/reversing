---
layout: post
title: "Comprimir Archivos En Formato Zip Con Javascript y Html"
date: 2021-05-01
---

<p>Este tema es similar al que escribí tiempo atrás este</p><p><a href="https://elblogdeflamer.blogspot.com/2019/08/codigo-crear-un-archivo-zip-usando.html">https://elblogdeflamer.blogspot.com/2019/08/codigo-crear-un-archivo-zip-usando.html</a><br /></p><p>pero ahora será un poco mas grafico para eso solo ocuparemos en el bloc de notas y el siguiente código</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Compresor de archivos Zip&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee&gt;Compresor de archivos Zip&lt;/marquee&gt;
&lt;center&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
Archivo a Comprimir:&lt;input type="file" size="70" id="ruta1"&gt;&lt;br&gt;&lt;br&gt;
Nombre Del archivo Comprimido:&lt;input type="text" id="ruta2" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="COMPRIMIR" onclick="compress()"&gt;
&lt;script&gt;
function compress()
{
   var fso = new ActiveXObject("Scripting.filesystemobject");
   var app = new ActiveXObject("shell.application");
   var path1 = document.getElementById("ruta1").value;
   var path2 = document.getElementById("ruta2").value;

   if(path1=="" || path2=="")
   {
      alert("Se Encontraron campos vacios");
   }
   else
   {
       path2+=".zip";
       var bin = "PK" + String.fromCharCode(5) + String.fromCharCode(6) + Array(19).join(String.fromCharCode(0)); 
       var file = fso.createtextfile(path2);
	   
       file.write(bin);
       file.close();
       app.namespace(path2).copyhere(path1);
       alert("Listo Archivo Comprimido Con Exito");

   }
}
&lt;/script&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>


<p></p><p>después le ponemos cualquier nombre y lo aguardamos con la extensión .hta</p><p>nos quedara un formulario como este</p><p><br /></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdgIxuuqJBhNViqT-Zi-ceuNpyVgJw2dTKxQB6XYoPtYmaGvs0JM2Jb6UHUpTUrz1pED4WO4DuPQoYkTJPaCZVnuZeQ-EBlWa38Xh8pqDFnSO_CyHFJOqWdPpJQXzdtqrI5K4B8K6h7Lg/s1199/Sin+t%25C3%25ADtulo.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="623" data-original-width="1199" height="332" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdgIxuuqJBhNViqT-Zi-ceuNpyVgJw2dTKxQB6XYoPtYmaGvs0JM2Jb6UHUpTUrz1pED4WO4DuPQoYkTJPaCZVnuZeQ-EBlWa38Xh8pqDFnSO_CyHFJOqWdPpJQXzdtqrI5K4B8K6h7Lg/w640-h332/Sin+t%25C3%25ADtulo.png" width="640" /></a></div><br /><p><br /></p><p>bueno saludos Flamer</p><p>&nbsp;</p>