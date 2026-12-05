---
layout: post
title: "Imprimir n numeros felices en Javascript y html"
date: 2025-06-22
---

<p>Hola amigos aqui les traigo otro aporte es un codigo mas, esta hecho en javascript, se trata&nbsp; de imprimir n numeros felices y mostrarlos en pantalla o en un cuadro de texto como lo hice yo bueno empesamos, primero tecleamos todo el codigo HTML que usaremos es este</p><p>
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Numeros Felices&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Dame n Numeros Felices A Encontrar:&lt;input type="text" id="num" style="text-align:center;"&gt;
&lt;input type="button" value="Encontrar" onclick="buscar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;textarea id="log" cols="50" rows="50"&gt;&lt;/textarea&gt;
&lt;/center&gt;
&lt;script&gt;
</code></pre><pre class="prettyprint"><code class="py">&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;</code></pre></div>


<p></p>
<div>bueno ya tenemos el codigo html ahora pasaremos a la funcion buscar es la siguiente</div><div><br /></div><div>
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">function buscar()
{
   let n=parseInt(document.getElementById("num").value,10) //convertimos el valor del campo de texto a entero
   if(n&gt;0) //pregunta si n es mayor a 0
   {
      let x=0 //inicializa x a 0
      while(n!=0) //pregunta si n es diferente a 0 si es asi entra y se repite el ciclo
      {
         x++ //incrementa x en 1 
	     if(bus(x)) //envia x a la funcion bus y regresa un valor booleano si es true quiere decir que el numero es feliz 
	     {
	        document.getElementById("log").value+=x.toString() + "\n" //agraga el valor al campo de texto log
		n-- //resta a n 1
	     } 
      }
   }
   else
   {
      alert("Error solo numeros mayores a 1") //envia un mensaje en pantalla
	  document.getElementById("num").value="" // limpia el cuadro de texto num
   }   
}
</code></pre></div>


</div><div><br /></div><div>1-como vemos primero tomamos el valor escrito en el campo de texto y lo convertimos a entero</div><div>2-despues pregunta si n es mayor a cero, si es mayor entra sino manda un mensaje en pantalla</div><div>3-inicializa x a 0</div><div>4-envia x a la funcion bus y regresa un valor booleano si es true quiere decir que el numero es feliz&nbsp;</div><div>5-si entro al if quiere decir que el valor x es un numero feliz asi que es agregado al campo de texto log</div><div>6-resta a n uno</div><div><br /></div><div>ahora veromos la funcion bus aqui esta</div><div><br /></div><div>

<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">function bus(numberx)
{
   let puntero= new Array() //declara un array
   let nnstr,largo,x,d,nn,suma=0 //declara las variables a usar
   nn=numberx //inicializa nn 
   do  //ciclo do while
   {
      nnstr=nn.toString() //convierte nn a string y es almacenado en la variable nnstr
      puntero.push(nn) //agrega un valor al array puntero
      largo=nnstr.length //toma la longitud de la variable nnstr y lo almacena en largo
      nn=0 //inicializa nn a 0
	  
	  for(x=0;x&lt;largo;x++) //ciclo for
	  {
	     d=parseInt(nnstr.substr(x,1),10) //toma el digito del numero en string del primero al ultimo en cada vuelta del for y lo convierte a entero 
	     d=Math.pow(d,2) //eleva al cuadrado el digito tomado 
	     nn+=d //le suma el valor obtenido de elevar al cuadrado a nn	 
	  }
   }while(puntero.indexOf(nn)==-1) //pregunta si el valor de nn se encuentra dentro del array si es asi se sale del ciclo do while
   
   if(nn==1) //pregunta si nn es igual a 1 si es asi retorna true y quiere decir que el numero es feliz
   {
     return true 
   }
   else
   {
     return false
   }   
}   
</code></pre></div>



</div><div><br /></div><div>1-en las primeras lineas de la funcion declara las variables a usar y un array llamado puntero</div><div>2-entra al ciclo do while y convierte nn a string para poder tomar digito por digito en el ciclo for</div><div>3-agrega el valor de nn al array, para poder preguntar despues si se encuentra dentro de el</div><div>4-toma la longitud de la variable nnstr y lo almacena en largo, para despues inicializar la variable nn a 0</div><div>5-tenemos un ciclo for donde la primera linea dentro de el es tomar digito por digito de uno en uno de nnstr y convertirlo a entero para despues elevarlo al cuadrado e irlos sumando a nn</div><div>6-en el while se pregunta si nn se encuentra en el array si no se encuentra entra de nuevo, si no entra devuelve false y quiere decir que no es un numero feliz</div><div><br /></div><div>bueno aqui les dejor el codigo completo</div><div><br /></div><div>

<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Numeros Felices&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Dame n Numeros Felices A Encontrar:&lt;input type="number" id="num" style="text-align:center;" min="1"&gt;
&lt;input type="button" value="Encontrar" onclick="buscar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;textarea id="log" cols="50" rows="50"&gt;&lt;/textarea&gt;
&lt;/center&gt;
&lt;script&gt;
function buscar()
{
   let n=parseInt(document.getElementById("num").value,10)
   if(n&gt;0)
   {
      let x=0
      while(n!=0)
      {
         x++  
	     if(bus(x))
	     {
	        document.getElementById("log").value+=x.toString() + "\n"
		    n--
	     } 
      }
   }
   else
   {
      alert("Error solo numeros mayores a 1")
	  document.getElementById("num").value=""
   }   
}
function bus(numberx)
{
   let puntero= new Array()
   let nnstr,largo,x,d,nn,suma=0
   nn=numberx
   do
   {
      nnstr=nn.toString()
      puntero.push(nn)
      largo=nnstr.length
      nn=0
	  
	  for(x=0;x&lt;largo;x++)
	  {
	     d=parseInt(nnstr.substr(x,1),10)
	     d=Math.pow(d,2)
	     nn+=d		 
	  }
   }while(puntero.indexOf(nn)==-1)
   
   if(nn==1)
   {
     return true 
   }
   else
   {
     return false
   }   
}   
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>



</div><div><br /></div><div>qui una foto del programa en ejecucion</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEji9hg-ZW2K8uMQ0VWdmLKe4JqkuyYmRl_9BPQb4rsYukLMWx2iyKDS206Dm5oGFNlYkuR97WTuVtKb1yP6UZRj6BuW4RdFtUC74KG0RwfSCy5OjTwJzeh5LpNKAMrrOesh6ZGleiQ9iSs5WxeI_GO0UpIViYF2nFSO49Tmnrtudb-7YIhbd28ZljSBcT4/s652/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="587" data-original-width="652" height="576" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEji9hg-ZW2K8uMQ0VWdmLKe4JqkuyYmRl_9BPQb4rsYukLMWx2iyKDS206Dm5oGFNlYkuR97WTuVtKb1yP6UZRj6BuW4RdFtUC74KG0RwfSCy5OjTwJzeh5LpNKAMrrOesh6ZGleiQ9iSs5WxeI_GO0UpIViYF2nFSO49Tmnrtudb-7YIhbd28ZljSBcT4/w640-h576/1.png" width="640" /></a></div><br /><div><br /></div><div><br /></div><div>si quieren probar el codigo solo copean este ultimo que es el codigo completo y lo pegan en el bloc de notas y lo aguardan con el nombre que quieran pero con la extension .html</div><div><br /></div><div>bueno saludos Flamer y espero les guste</div><div><br /></div><br />
