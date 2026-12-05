---
layout: post
title: "Solucion al Crackme 0.2 De Lafarge's"
date: 2026-11-10
---

<p>Hola amigos hoy veremos la solución al crackme de lafarge's el número 0.2, ya que también está la versión 2, pero este tiene un cero por delante así que este es</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeDudShyphenhyphenzw5YmkorZwbpjr_ys4RXCTOkqy-CkPlZ-3Qqto1Ukl5BuZ1RbYyXUmRmXfLU3nE3cCNGNtiwQEqZiY7nOxuDl8tqjFznK59bK7Ebcmkryfg-Wa-DSulnsDJZW5DW6RtquOIln9tsc7PTjAM1Z3ggZ-mNeHRv4gn_6jQew6xBLvfXNsvh94UfE/s304/Captura%20de%20pantalla%202026-11-10%20122109.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="206" data-original-width="304" height="206" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeDudShyphenhyphenzw5YmkorZwbpjr_ys4RXCTOkqy-CkPlZ-3Qqto1Ukl5BuZ1RbYyXUmRmXfLU3nE3cCNGNtiwQEqZiY7nOxuDl8tqjFznK59bK7Ebcmkryfg-Wa-DSulnsDJZW5DW6RtquOIln9tsc7PTjAM1Z3ggZ-mNeHRv4gn_6jQew6xBLvfXNsvh94UfE/s1600/Captura%20de%20pantalla%202026-11-10%20122109.png" width="304" /></a></div><br /><p>Asi que primero lo abrimos con el x32dbg y buscamos en las string y vemos lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh2kABuNM2OgB-tAm689W7v837lTGsXWuqoBCblzwPsPQWISYjGwV8XINCZ6RCoP_bmOoq5UylKCM3e4oxmw292uQurvz7Xfok84-TOAwQ37y6n-s9qEIhkvPdhyl0YnG4DaT9AsIJNYnVLFmoBYEDj8-IdTSHeEVPol2jMX-VQ8TPbZSwsFBwKc9X0F0w/s1067/Captura%20de%20pantalla%202026-11-10%20122409.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="276" data-original-width="1067" height="104" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh2kABuNM2OgB-tAm689W7v837lTGsXWuqoBCblzwPsPQWISYjGwV8XINCZ6RCoP_bmOoq5UylKCM3e4oxmw292uQurvz7Xfok84-TOAwQ37y6n-s9qEIhkvPdhyl0YnG4DaT9AsIJNYnVLFmoBYEDj8-IdTSHeEVPol2jMX-VQ8TPbZSwsFBwKc9X0F0w/w400-h104/Captura%20de%20pantalla%202026-11-10%20122409.png" width="400" /></a></div><br /><p>Asi que damos doble clic y nos manda a esta zona</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgUWR3MKP16Ls23YoAZvJ0fIUv5f9xXxfLphTpLChuyqcJ_IXXAJpEDqLXYNF27rpYGx8Jht89FFL3A_xkkUUjnaCrejOt5KrlNdryqw66dedhteSlJ6IftArMn4rNbggv0WQ11JFo49a_yUwygXOu_ffhd1VwOha-06lrj3qF_jgKEHyMV6IQ6402KLSE/s1472/Captura%20de%20pantalla%202026-11-10%20122719.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="815" data-original-width="1472" height="221" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgUWR3MKP16Ls23YoAZvJ0fIUv5f9xXxfLphTpLChuyqcJ_IXXAJpEDqLXYNF27rpYGx8Jht89FFL3A_xkkUUjnaCrejOt5KrlNdryqw66dedhteSlJ6IftArMn4rNbggv0WQ11JFo49a_yUwygXOu_ffhd1VwOha-06lrj3qF_jgKEHyMV6IQ6402KLSE/w400-h221/Captura%20de%20pantalla%202026-11-10%20122719.png" width="400" /></a></div><br /><p>Como podemos ver en esa parte se genera el serial así que nos iremos hasta la línea <span style="color: #2b00fe;">00401151 </span>donde se encuentra una comparación donde pregunta si el nombre que ingresamos es mayor a 3 dígitos, ya que unas líneas arriba tomo el nombre que ingresamos con la API <span style="color: red;">GetDlgItem</span> en la línea <span style="color: #2b00fe;">0040113D </span>y ponemos un breakpoint en esa línea.... Asi que lo ejecutamos e ingresamos como nombre "polon" y como serial "123456", ya que hemos ingresado nuestro nombre mayor a 3 dígitos nos iremos traceando hasta la línea <span style="color: #2b00fe;">004011EC </span>donde xorea cada dígito del nombre con estos valores</p><p>5F 72 20 3C 28 29 3C 31 2D 5A 32 5B 6C 35 2C 5E</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhAkacpyXF1-oxGP4NwW9lQ87A40bhD9Sdz8ILQL0eZ3U1G0wZDtdCIHgIq5j8NEAoH6WgTZ6TIPiX9-YJKTmWKMsYA3gHxIdFmMF68ZBoODHB6i_OTVduowKFq9SUf9HoB9WwQ8gkC9xkuIWePhr7cigQKh63xqjgAPlFkdKyj2uuXsB-AbslYRlQUPRQ/s1781/Captura%20de%20pantalla%202026-11-10%20123844.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="884" data-original-width="1781" height="199" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhAkacpyXF1-oxGP4NwW9lQ87A40bhD9Sdz8ILQL0eZ3U1G0wZDtdCIHgIq5j8NEAoH6WgTZ6TIPiX9-YJKTmWKMsYA3gHxIdFmMF68ZBoODHB6i_OTVduowKFq9SUf9HoB9WwQ8gkC9xkuIWePhr7cigQKh63xqjgAPlFkdKyj2uuXsB-AbslYRlQUPRQ/w400-h199/Captura%20de%20pantalla%202026-11-10%20123844.png" width="400" /></a></div><br /><p>Como podemos ver toma el primer dígito del nombre lo xorea con 5F y después el valor es aguardado en el registro EAX y luego es dividido entre 19 en hexadecimal que en decimal es 25</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjcrN_6gZqozBef59tLz-tJVgOuP16t18oozv0BaY7JTyntv424E4sKbNAi3o6b694uhyc5J1EDye1li5A7wZUagT_XVrWSF7YeN_ZefhoGp2Ek8s33G2zusx4ZmdvsasMAbNuLlquaNdYNxqjnXGg8PQwU6K2LVRMnizVUwcBEz-R_eEyqg4yEv0n0rQo/s1644/Captura%20de%20pantalla%202026-11-10%20125053.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="874" data-original-width="1644" height="213" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjcrN_6gZqozBef59tLz-tJVgOuP16t18oozv0BaY7JTyntv424E4sKbNAi3o6b694uhyc5J1EDye1li5A7wZUagT_XVrWSF7YeN_ZefhoGp2Ek8s33G2zusx4ZmdvsasMAbNuLlquaNdYNxqjnXGg8PQwU6K2LVRMnizVUwcBEz-R_eEyqg4yEv0n0rQo/w400-h213/Captura%20de%20pantalla%202026-11-10%20125053.png" width="400" /></a></div><br /><p>Y toma el residuo para después sumarle 41 en hexadecimal que en decimal es 65</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiFIwOswv038LwhqBGPqKm7M8h5P5CyNiPKZKsjMn6nBAdJ-H6lzTrS-mEBYKmssuvrpzmIhpizOVHvM0pmKoWOyrxBLKk6u3NjXmADdAJel0f6wtxLF4SHdPQXAzS07wkMMmM-sXIXYfMYdCAwHIyDsV8Wx_fTfpc4WXpUqrb5GBWkoNxEOcD2t1L4Z_A/s1746/Captura%20de%20pantalla%202026-11-10%20125547.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="875" data-original-width="1746" height="200" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiFIwOswv038LwhqBGPqKm7M8h5P5CyNiPKZKsjMn6nBAdJ-H6lzTrS-mEBYKmssuvrpzmIhpizOVHvM0pmKoWOyrxBLKk6u3NjXmADdAJel0f6wtxLF4SHdPQXAzS07wkMMmM-sXIXYfMYdCAwHIyDsV8Wx_fTfpc4WXpUqrb5GBWkoNxEOcD2t1L4Z_A/w400-h200/Captura%20de%20pantalla%202026-11-10%20125547.png" width="400" /></a></div><p>Y el resultado se almacena en memoria, luego toma el segundo dígito, lo xorea y el resultado lo divide por 19 para después el resultado le suma 41 al residuo y si el nombre tiene 5 dígitos cuando llegue al último dígito vuelve al primer dígito del nombre y hace lo mismo, pero sigue con el xoreo del los valores de arriba con estos que son los mismos</p><p>5F 72 20 3C 28 29 3C 31 2D 5A 32 5B 6C 35 2C 5E</p><p>Sale del ciclo hasta que xorea por 5E que es el último valor, líneas más abajo el resultado lo divide en 4 partes con 3 guiones con una distancia de 4 dígitos de por medio si&nbsp; el resultado fue</p><p>AAAAAAAAAAAAAAAA</p><p>Lo divide asi</p><p><span style="color: red;">AAAA</span>-<span style="color: #2b00fe;">AAAA</span>-<span style="color: red;">AAAA</span>-<span style="color: #2b00fe;">AAAA</span></p><p>En 4 partes con 3 güines.... Esto lo hace en las líneas <span style="color: #2b00fe;">0040120C</span>,&nbsp; &nbsp;<span style="color: #2b00fe;">00401220</span>,&nbsp; &nbsp; <span style="color: #2b00fe;">00401234</span></p><p>luego vemos que en la línea <span style="color: #2b00fe;">00401285 </span>compara el serial que ingresamos por este</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj37tmDNaNvU3EteCVhd7CIzD3UKKlyirUkrrEmyf7vSvMYV7_qDLpb48HkkzkVHeK9HsSRS8xKu4H-ruEwPDYBN1KwpPCIseYzXdVOia1bwB10sIC57eoLKB56Fz4KJKcl9YBNf0aqsJKAqKY_hdqax0-Jhs9UsiDp-i25hmXClplBxNqB2acFmZTWeW0/s1553/Captura%20de%20pantalla%202026-11-10%20130529.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="802" data-original-width="1553" height="206" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj37tmDNaNvU3EteCVhd7CIzD3UKKlyirUkrrEmyf7vSvMYV7_qDLpb48HkkzkVHeK9HsSRS8xKu4H-ruEwPDYBN1KwpPCIseYzXdVOia1bwB10sIC57eoLKB56Fz4KJKcl9YBNf0aqsJKAqKY_hdqax0-Jhs9UsiDp-i25hmXClplBxNqB2acFmZTWeW0/w400-h206/Captura%20de%20pantalla%202026-11-10%20130529.png" width="400" /></a></div><br /><p>Aqui mi codigo del keygen</p><p>



</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 0.2 De Lafarge's  ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Crackme 0.2 De Lafarge's  ...:::Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&lt;/label&gt;
&lt;input type="text" id="nom" size='40' style="background-color:Gray;color:white;text-align:center;" maxlength="15"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='60' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()"&gt;
&lt;/center&gt;
&lt;script&gt;
function copiar1() 
{
   let c=document.getElementById('nom'); 
   navigator.clipboard.writeText(c.value);
}
function copiar2() 
{
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{ 
   const constante=new Array(95,114,32,60,40,41,60,49,45,90,50,91,108,53,44,94);//5F 72 20 3C 28 29 3C 31 2D 5A 32 5B 6C 35 2C 5E
   const separa=new Array(3,7,11);
   let n=document.getElementById("nom").value;
   let x,digi,c=0,xore,clave="",cc=0;;
   
   if(n.length&gt;3 &amp;&amp; n.length&lt;16)
   {
      for(x=0;x&lt;constante.length;x++)
      {
         digi=n[c].charCodeAt(0);
	     xore=digi ^ constante[x];
	     xore=xore % 25;
	     xore=xore + 65;
	     clave+=String.fromCharCode(xore);
	     c++;
	     if(c==n.length)
	     {
	        c=0;
	     }
	     if(x==separa[cc])
	     {
	        clave+="-";
                cc++;		 
	     }
      }
   
      document.getElementById("pass").value= clave.toUpperCase();
  }
  else
  {
     alert("Error Numero De Digitos Incorrecto, Minimo 4 y Maximo 15");
  }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>









<p></p><p>Aqui una foto de el keygen</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWRQvMDjgZwl8Ztv_G9INCOb8BGEPIEinBAa0xXIOiqf2dNdylazpKyItzdLwl3UTUbbLGFlI_VInkY__aUOrZdapujMgyvRch2httx6ZDIsAH29JLmCA6ODXxIyNCKlIXG3hMGQKC4nybYlEhTAZhplorFIGq6iNHn_K6ASnRIS-iGjUjtJrWnxNsX0k/s862/Captura%20de%20pantalla%202026-11-10%20130837.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="206" data-original-width="862" height="95" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWRQvMDjgZwl8Ztv_G9INCOb8BGEPIEinBAa0xXIOiqf2dNdylazpKyItzdLwl3UTUbbLGFlI_VInkY__aUOrZdapujMgyvRch2httx6ZDIsAH29JLmCA6ODXxIyNCKlIXG3hMGQKC4nybYlEhTAZhplorFIGq6iNHn_K6ASnRIS-iGjUjtJrWnxNsX0k/w400-h95/Captura%20de%20pantalla%202026-11-10%20130837.png" width="400" /></a></div><br /><p>Asi que ingresamos ese valor y nos arroja este mensaje</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhobt_-G60IBz3IH9u7-vVoB8j0hamcXOulQJIRwVJX8HPMBmLHLEi63Jj6IMn14CLqa2hbYsehquLXqI9gCSMQikWW0nYQiYVYGUFmTumxJQ2zFKiijOsfnfJomTbbNqsQCpPEBwB75Pe2F27SGB8jg1ELXHagbi850hPcV1iQlzZyCdTeKxEahpKyoqc/s807/Captura%20de%20pantalla%202026-11-10%20131002.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="549" data-original-width="807" height="218" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhobt_-G60IBz3IH9u7-vVoB8j0hamcXOulQJIRwVJX8HPMBmLHLEi63Jj6IMn14CLqa2hbYsehquLXqI9gCSMQikWW0nYQiYVYGUFmTumxJQ2zFKiijOsfnfJomTbbNqsQCpPEBwB75Pe2F27SGB8jg1ELXHagbi850hPcV1iQlzZyCdTeKxEahpKyoqc/s320/Captura%20de%20pantalla%202026-11-10%20131002.png" width="320" /></a></div><br /><p>Bueno eso es todo saludos Flamer y espero les guste</p>