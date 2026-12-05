---
layout: post
title: "Abrir, Agregar  y Extraer archivos zip en javascript y html Codigo"
date: 2022-03-05
---

<p>&nbsp;hola amigos aqui les dejo un codigo en javascript y HTML que sirbe para ver los archivos que estan dentro de un zip, asi como agregar y tambien extraerlos</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/a/AVvXsEgol9tRqCzW1HcVqaSJBAcOeqD9ZspNFrj6VX2WO3MHqbrVW5mY66c5BRRzjyOx9cbQvIbW1xzhyHZskdfLmbLOWxmpgwZUjEIjigr-9bqbQmTeUb-KsZhMP-5mJgNRwpcdHybVYziD1bTKz6b1a6p-ZekVBx4R22ExqNFzjS1haxbKxdCAcRAk05q_=s1195" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="586" data-original-width="1195" height="314" src="https://blogger.googleusercontent.com/img/a/AVvXsEgol9tRqCzW1HcVqaSJBAcOeqD9ZspNFrj6VX2WO3MHqbrVW5mY66c5BRRzjyOx9cbQvIbW1xzhyHZskdfLmbLOWxmpgwZUjEIjigr-9bqbQmTeUb-KsZhMP-5mJgNRwpcdHybVYziD1bTKz6b1a6p-ZekVBx4R22ExqNFzjS1haxbKxdCAcRAk05q_=w640-h314" width="640" /></a></div><br />&nbsp;<p></p><p style="text-align: center;"><span style="color: #ffa400; font-size: large;"><b>Codigo</b></span></p><p><br /></p><div>
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;ziper&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;marquee&gt;&lt;label style="color:white;"&gt;Zipeador By Flamer&lt;/label&gt;&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;label style="color:white;"&gt;Archivo ZIP:&lt;/label&gt;
&lt;input type="file" id="ruta" size="100" style="text-align:center;background:black;color:white;" id="zip"&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Agregar ZIP:&lt;/label&gt;
&lt;input type="file" id="add" size="100" style="text-align:center;background:black;color:white;" id="zip" disabled&gt;&lt;br&gt;&lt;br&gt;
&lt;textarea id="log" rows="10" style="width:300;background:black;color:white;"&gt;&lt;/textarea&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Ver Archivos Del Zip" onclick="Abrir(1)"&gt;
&lt;input type="button" value="Extraer Archivos Del Zip" onclick="Abrir(2)"&gt;&lt;input type="button" value="Agregar Archivos Al Zip" onclick="agrega()"&gt;
&lt;/center&gt;
&lt;script&gt;
var app,fso
app   = new ActiveXObject("shell.application")
fso=new ActiveXObject("scripting.filesystemobject")

function agrega()
{
   var archi,f,z,file

   archi = document.getElementById("ruta").value
   f=fso.getfile(archi)
   z=f.type.indexOf("zip")

   if(fso.fileexists(archi) &amp;&amp; z==-1)
   {
      document.getElementById("add").disabled=false
      document.getElementById("add").click() 
	  file=document.getElementById("add").value
	  app.namespace(archi).copyhere(file)
	  alert("Archivo comprimido con exito")
   }
   else
   {
      alert("Archivo no existente o archivo incorrecto")
   }
}
function Abrir(op)
{
   var files,f,archi 
   archi = document.getElementById("ruta").value
   
   if(archi!="")
   {
      if(archi.indexOf(".zip")!=-1)
	  {
          if(op==1)
		  {
		     ver(archi)
		  }
		  else if(op==2)
		  {
		     Extraction(archi)
		  }
	  }
      else
      {
         alert("El archivo seleccionado no es un Zip")
      }	  
   }
   else
   {
      alert("Campo file Vacio")
   }   
}
function ver(archi)
{
   var f,files
   document.getElementById("log").value=""   
   files=app.namespace(archi).items()

   for(f=0;f&lt;files.count;f++)
   {
      document.getElementById("log").value+=files.item(f) + "\n"
   }
}
function Extraction(archi)
{
   var nom,carpeta     
   nom=fso.getfile(archi)
   carpeta=nom.name.replace(".zip","")

   if(!fso.folderexists(carpeta))

   {
      fso.createfolder(carpeta)
	  alert("carpeta "+ carpeta + " creada con exito")
   }
   app.namespace(carpeta).copyhere(app.namespace(archi).Items()) 
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>


</div><div><br /></div><div>bueno saludos y espero les guste</div><div><br /></div>