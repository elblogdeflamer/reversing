---
layout: post
title: "Solucion al Reto Key File ReverseMe"
date: 2026-06-09
---

<div>Hola amigos hoy veremos como crear el archivo de registro del reto Key File ReverseMe, es un reto sencillo solo tenemos que crear el archivo de registro en la misma ubicación donde se encuentra el ejercicio, una cosa el archivo no tiene ventana así que solo les mostraré los mensajes o MenssageBox que nos envía, al ejecutarlo nos envía este, ya que no tenemos el archivo de registro.</div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYoPnftjGiyWJpgljvp3L_B8qCZtDjGyS1jK6AZ1uYwojgX5ZcmdPhvjqv7Rpe8EabBjYf29CGEOR8eclK7FcnZ36heXD9znzRagu-i2qMpthaKd6tt3SKegvCS4GstrZHkO17G1AOis9DooDlY-mHgq_bS3U1j01jyybbPKYc8iL7uVNzpdW_20burd0/s327/Captura%20de%20pantalla%202026-06-09%20150409.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="143" data-original-width="327" height="140" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYoPnftjGiyWJpgljvp3L_B8qCZtDjGyS1jK6AZ1uYwojgX5ZcmdPhvjqv7Rpe8EabBjYf29CGEOR8eclK7FcnZ36heXD9znzRagu-i2qMpthaKd6tt3SKegvCS4GstrZHkO17G1AOis9DooDlY-mHgq_bS3U1j01jyybbPKYc8iL7uVNzpdW_20burd0/s320/Captura%20de%20pantalla%202026-06-09%20150409.png" width="320" /></a></div><div><br /></div><div>Como pueden ver en el mensaje nos dice que no estamos registrados, y también dice en el título el nombre del reto.</div><div>Si se preguntan como crear el archivo de registro o como se llama pues bueno, el archivo se debe llamar "keyfile.dat" y dentro del archivo la clave debe contener de 8 dígitos&nbsp; "G" al principio y los demás dígitos pueden ser aleatorios pero esta clave tiene que ser mayor de 16 dígitos, aquí les dejo un programa en JavaScript y HTML para que lo vean y prueben.</div></div><div><br /></div><div>
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Reto Key File ReverseMe  ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Creador de archivo De Registro ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="file" id="archi" size="50"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Crear Archivo" onclick="crear()"&gt;
&lt;/center&gt;
&lt;script&gt;
function crear()
{
   var f=document.getElementById("archi").value;
   
   if(f=="")
   {
      alert("Error ruta vacia");
   }
   else
   {
	  var cadena="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
	  var largo=cadena.length - 1;
	  var posi,pws="GGGGGGGG";
	  var rand=parseInt(Math.random()*(50-8) + 8);
	  var fso=new ActiveXObject("Scripting.FileSystemObject");
	  
	  for(var x=0;x&lt;rand;x++)
	  {
	     posi=parseInt(Math.random()*(largo-0)+0);
	     digi=cadena.substr(posi,1);
	     pws+=digi;
	  }
	  posi=f.lastIndexOf("\\");
	  var ruta=f.substr(0,posi);
	  var file=fso.CreateTextFile(ruta + "\\keyfile.dat",true);
	  file.WriteLine(pws);
	  file.Close();
	  
	  alert("Archivo De Registro Hecho correctamente");
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  

  
  
  
</div><div><br /></div><div>Bueno el programa sebe así.... Nota: si lo quieren probar solo copean y aguardan en el bloc de notas como "creador.hta"</div><div><br /></div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTe6sseIOU3bgW1MhCPHvIpUNTgxIDN3mkk1wuzbFCvDDZzqRHUd78nWFQZod0Y9GRajUsY1sa9DJ1r3Wcl6BmLmivNi0-reviUurT1CCIafWlXRr3zIgO7ur2lHZ6zZ33LJzNqRf8UT-htZmwd-uS7knGhTIIDwhYiiNB7OCuK3z0qsFJIOG2odllba4/s1091/Captura%20de%20pantalla%202026-06-09%20151924.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="368" data-original-width="1091" height="216" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTe6sseIOU3bgW1MhCPHvIpUNTgxIDN3mkk1wuzbFCvDDZzqRHUd78nWFQZod0Y9GRajUsY1sa9DJ1r3Wcl6BmLmivNi0-reviUurT1CCIafWlXRr3zIgO7ur2lHZ6zZ33LJzNqRf8UT-htZmwd-uS7knGhTIIDwhYiiNB7OCuK3z0qsFJIOG2odllba4/w640-h216/Captura%20de%20pantalla%202026-06-09%20151924.png" width="640" /></a></div><br /><div><br /><br /></div><div>Bueno buscamos la ruta del reto y creamos el archivo presionando el botón y nos arroja lo siguiente</div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEixsO9ciHLCgXHoppaJMx6jbMfFGnjlWhuP9tORb8vPUsRWRtqVhkTmahs1e6KjKyQ1trkSXtnVV3OIWfRBcWaQLW435uuJ0wcL__wya8ZMULefWeBhFXkURM3FB8Z0f8ApNcSC5BR4Fha3zGgfgZJK6T_7KkiKrObgOaEqtzsCWxO3aVw3ogg7lRSGk50/s830/Captura%20de%20pantalla%202026-06-09%20152157.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="340" data-original-width="830" height="164" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEixsO9ciHLCgXHoppaJMx6jbMfFGnjlWhuP9tORb8vPUsRWRtqVhkTmahs1e6KjKyQ1trkSXtnVV3OIWfRBcWaQLW435uuJ0wcL__wya8ZMULefWeBhFXkURM3FB8Z0f8ApNcSC5BR4Fha3zGgfgZJK6T_7KkiKrObgOaEqtzsCWxO3aVw3ogg7lRSGk50/w400-h164/Captura%20de%20pantalla%202026-06-09%20152157.png" width="400" /></a></div><br />&nbsp;&nbsp;</div><div>Ahora vamos a ver los archivos de la carpeta y se ven así</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhM197lOpsi8V3v2v51krAqNVS1LWB6zi69wjDAnZlQFmw-9K5nVWH8hnZt5kKdkwSudQonbEAGGF9WOdcFEIgbLfIm2ogHM6MCfbFjGXR0v85as7G4DLOxtIMt6nwlXZnLWn2z0qT2Yrg62PddmucuBkML7PMfdKkV6o0me5lSTa2kM8xIeUdZW1AQbrg/s399/Captura%20de%20pantalla%202026-06-09%20152351.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="260" data-original-width="399" height="261" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhM197lOpsi8V3v2v51krAqNVS1LWB6zi69wjDAnZlQFmw-9K5nVWH8hnZt5kKdkwSudQonbEAGGF9WOdcFEIgbLfIm2ogHM6MCfbFjGXR0v85as7G4DLOxtIMt6nwlXZnLWn2z0qT2Yrg62PddmucuBkML7PMfdKkV6o0me5lSTa2kM8xIeUdZW1AQbrg/w400-h261/Captura%20de%20pantalla%202026-06-09%20152351.png" width="400" /></a></div><br /><div>Ahora lo ejecutamos y nos arroja lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWmvToQIfziQ53KEQyAsI72NE2nMB2NFJWiuo-x63gWLyVD8CZD2c7Tvfoyh50OePhymSQYytZ0SyT8xFAAOxPguSwGubVNjBr2tPgXu7-v13sJVuAGq3LWm642bRKedsXMIvtF0ZCoGNWqMMvYCM9-X0WYtjV-lg3fI8teckABzz4Xc6O3-O0bnSACh8/s204/Captura%20de%20pantalla%202026-06-09%20152519.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="148" data-original-width="204" height="148" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWmvToQIfziQ53KEQyAsI72NE2nMB2NFJWiuo-x63gWLyVD8CZD2c7Tvfoyh50OePhymSQYytZ0SyT8xFAAOxPguSwGubVNjBr2tPgXu7-v13sJVuAGq3LWm642bRKedsXMIvtF0ZCoGNWqMMvYCM9-X0WYtjV-lg3fI8teckABzz4Xc6O3-O0bnSACh8/s1600/Captura%20de%20pantalla%202026-06-09%20152519.png" width="204" /></a></div><div><br /></div>Bueno como pueden ver el reto asido superado y la clave que nos generó o que esta adentro del archivo es esta:<div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKndnSdlmzBp5_nt9z2UMj4AC1PWOIKd2Z0ppYbeiOtAqP4hlm37YoJRPZhXqTzI_UYZ87ur24ola_b7ywmtcdpea_A7qiIj8yg-K5IuIIwyWnHzisD5J20QCndCUJKaQkhx4m3_sE88YH5_7ngd49oLaSuP69vGBCIp00137YhwqFOJzKaB27gH8EMCs/s504/Captura%20de%20pantalla%202026-06-09%20152707.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="60" data-original-width="504" height="76" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKndnSdlmzBp5_nt9z2UMj4AC1PWOIKd2Z0ppYbeiOtAqP4hlm37YoJRPZhXqTzI_UYZ87ur24ola_b7ywmtcdpea_A7qiIj8yg-K5IuIIwyWnHzisD5J20QCndCUJKaQkhx4m3_sE88YH5_7ngd49oLaSuP69vGBCIp00137YhwqFOJzKaB27gH8EMCs/w640-h76/Captura%20de%20pantalla%202026-06-09%20152707.png" width="640" /></a></div><br /><br /></div><div>Bueno espero les haya gustado saludo Flamer y hasta la próxima</div><div><br /></div>