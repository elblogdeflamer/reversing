---
layout: post
title: "Solucion Generador De Claves Del Reto 1 De Cruehead"
date: 2026-01-23
---

<p>Hola amigos hoy les traigo el generador de claves del crackme 1 De Cruehead es algo muy sensillo pero como yo lo hice en HTML y Javascript tal ves sevea un poco grande el codigo pero es por que quiero que se vea con cuadros de textos, botones y buena presentacion no me gusta el medio consola de cmd, con c++ y python si pudiera ponerle musica le pondria como los viejos keygenes y crackmes con sonido pero en fin aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhNl32iIgW496HBOyJ7YNT6A6jxGskgfQc0ymoaJdckLgUyEhQw3xKHnWBybc3nCLRZPuJE593GP5S8cG6KFKoUj54JWZaghlFgJNEfJw9pydxYjNNVgsZY4xBZSJZVZyvpwI0yiru_77aoUb0coeSnXh1uoM2wA2SEcFxGHnSIIMbqhA7ZSNCzlS2MvZg/s397/Captura%20de%20pantalla%202026-01-23%20094831.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="355" data-original-width="397" height="286" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhNl32iIgW496HBOyJ7YNT6A6jxGskgfQc0ymoaJdckLgUyEhQw3xKHnWBybc3nCLRZPuJE593GP5S8cG6KFKoUj54JWZaghlFgJNEfJw9pydxYjNNVgsZY4xBZSJZVZyvpwI0yiru_77aoUb0coeSnXh1uoM2wA2SEcFxGHnSIIMbqhA7ZSNCzlS2MvZg/s320/Captura%20de%20pantalla%202026-01-23%20094831.png" width="320" /></a></div><br /><p>ahora si ponemos un nombre al azar y serial cualquiera nos arroja el siguiente mensaje aqui esta</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj-yUemeW7s7x21oJZlXH-CfkEOVdI0UJW9_SZVKy6JNJ7CUcyRASNI0ZtVjyRwU32OzeFFQBxDWxfImFe23GbFBuOWR_zXyWsEoFbbRml2xLgsptqLDJXlVQtZu0o2oJ0gw_pDQ9_p0XrZp30CI7-nH9YlmHLRVSY5TLJkf1ssvmyHyW2HGGXvHPBpBWw/s328/Captura%20de%20pantalla%202026-01-23%20095058.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="269" data-original-width="328" height="262" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj-yUemeW7s7x21oJZlXH-CfkEOVdI0UJW9_SZVKy6JNJ7CUcyRASNI0ZtVjyRwU32OzeFFQBxDWxfImFe23GbFBuOWR_zXyWsEoFbbRml2xLgsptqLDJXlVQtZu0o2oJ0gw_pDQ9_p0XrZp30CI7-nH9YlmHLRVSY5TLJkf1ssvmyHyW2HGGXvHPBpBWw/s320/Captura%20de%20pantalla%202026-01-23%20095058.png" width="320" /></a></div><br />&nbsp;<p></p><p>asi que aqui les dejo el codigo del keygen o generador de claves</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme 1 De Cruehead ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Generador De Claves Del Crackme 1 De Cruehead ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="nick" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="102" value="Generar" onclick="generar()"&gt;
&lt;input type="button" id="104" value="Limpiar" onclick="limpia()"&gt;&lt;br&gt;&lt;br&gt;

&lt;/center&gt;
&lt;script&gt;
function copiar1() 
{
   let c=document.getElementById('nick'); 
   c.select();
   document.execCommand('copy');
}
function copiar2() 
{
   let c=document.getElementById('pass'); 
   c.select();
   document.execCommand('copy');
}
function limpia()
{
   document.getElementById("nick").value="";
   document.getElementById("pass").value="";
}
function generar()
{   
   let nom=document.getElementById("nick").value.toString();
   let x,clave,digi,suma=0,d;
   
 
    if(/\d/.test(nom))
    {
       alert("Error El Campo No Debe De Tener Numeros");
    }
    else
    {
       nom=nom.toUpperCase();
	
	   for(x=0;x&lt;nom.length;x++)
	   {
	      digi=nom.substr(x,1);
	      d=digi.charCodeAt(0);
	      suma+=d;
	   }	
	   clave= suma ^ 22136 
	   clave=clave ^ 4660;
    }
    document.getElementById("pass").value=clave;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

</code></pre></div>



<p></p><p>ahora lo copeamos y pegamos en el bloc de notas para despues aguarlo con el nombre "key.html" y pasamos a ejecutarlo y nos queda asi</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQYL3FCJzIBxWid8FKuIXEvh-cKA1cQAKlcylWYbpjz1OkNYn_rTNh_Y1aHBpvWlfZeY8ruVZaw6mk1uPQ1O_B5Ep7oPyW3THVpmJ3FfjDz6gH2h3CMxJ2L-q4USzNTNdle3lB7oMCbnGXKLn__IqpRwVM-81Wyw118mDoa-JJCyKAMmXsD0Esgz4QE6E/s874/Captura%20de%20pantalla%202026-01-23%20095739.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="207" data-original-width="874" height="152" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQYL3FCJzIBxWid8FKuIXEvh-cKA1cQAKlcylWYbpjz1OkNYn_rTNh_Y1aHBpvWlfZeY8ruVZaw6mk1uPQ1O_B5Ep7oPyW3THVpmJ3FfjDz6gH2h3CMxJ2L-q4USzNTNdle3lB7oMCbnGXKLn__IqpRwVM-81Wyw118mDoa-JJCyKAMmXsD0Esgz4QE6E/w640-h152/Captura%20de%20pantalla%202026-01-23%20095739.png" width="640" /></a></div><br /><p></p><p>asi que ingresamos el nombre y serial y nos arroja el siguiente mensaje</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgSbDmIduBqRsOI4ncvKki8qnwFfs3VjTGhFNJ737BlL-ZMzcs3RLbohD5BgwlemuXv13dnAvfDfx3MYWtpcAiq6sIzzAgzhzd53ZrcKBmbakKQmF5tTrM7OAH8BSxuxrAZz-K0bdU7BbmXHWDYJIWWPckHl7aIV_xqfZyRVLavp3Q7nxOotBGbszEHCLg/s322/Captura%20de%20pantalla%202026-01-23%20095922.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="300" data-original-width="322" height="298" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgSbDmIduBqRsOI4ncvKki8qnwFfs3VjTGhFNJ737BlL-ZMzcs3RLbohD5BgwlemuXv13dnAvfDfx3MYWtpcAiq6sIzzAgzhzd53ZrcKBmbakKQmF5tTrM7OAH8BSxuxrAZz-K0bdU7BbmXHWDYJIWWPckHl7aIV_xqfZyRVLavp3Q7nxOotBGbszEHCLg/s320/Captura%20de%20pantalla%202026-01-23%20095922.png" width="320" /></a></div><br /><p>para los que no saben ingles dice que pasen buenas noches jajajaja es broma dice que buen trabajo he intenten el siguiente crackme saludos y espero les guste Flamer</p><br />