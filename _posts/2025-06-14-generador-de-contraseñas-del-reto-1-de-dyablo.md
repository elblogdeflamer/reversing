---
layout: post
title: "Generador De Contraseñas Del Reto 1 De Dyablo"
date: 2025-06-14
---

<p>Hola amigos aqui les traigo otro generador de contraseñas esta ves del reto1 de Dyablo, como no puedo explicar como funciona ensamblador solo les dejare el codigo en html y javascript bueno aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhjFu3zK60Lq4idWFKZsuozGzhC3CITgSLtUAh3hCDG1rszKzT7jUWRwKIMfCibuDN8pKPVUQf5oBUarzMyylQLdLZf-zkL4Mz__87WYBmqtX89aNrETemmwU9OHCiCBEg8x_yNxV9pyOssgazUYgnyWUE4alPzwfgVGgJDbjcwhTNbj21VUb8iOcojld8/s317/gg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="221" data-original-width="317" height="221" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhjFu3zK60Lq4idWFKZsuozGzhC3CITgSLtUAh3hCDG1rszKzT7jUWRwKIMfCibuDN8pKPVUQf5oBUarzMyylQLdLZf-zkL4Mz__87WYBmqtX89aNrETemmwU9OHCiCBEg8x_yNxV9pyOssgazUYgnyWUE4alPzwfgVGgJDbjcwhTNbj21VUb8iOcojld8/s1600/gg.png" width="317" /></a></div><br /><p>como ven tenemos que activar el boton asi que lo abrimos con un editor hexadecimal y modificamos el siguiente byte aqui una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5oGdmsHPE4B7q13nAQ9rj_R63wilA3DD39VxtMHoieB6BOphpUnvkBhr9IndLrOL2PASopEBCuJ_JKKyE75eVXZOPpX-zUbAvYyId0aFFWk7OHoDG1VslMecKRNJgdk-HPN0-t1Qd04L-dOese0ViaJ9hxB1LrrREJj_hOkBGwYaHGmfycIwbICWo-dQ/s1535/2.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="689" data-original-width="1535" height="288" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5oGdmsHPE4B7q13nAQ9rj_R63wilA3DD39VxtMHoieB6BOphpUnvkBhr9IndLrOL2PASopEBCuJ_JKKyE75eVXZOPpX-zUbAvYyId0aFFWk7OHoDG1VslMecKRNJgdk-HPN0-t1Qd04L-dOese0ViaJ9hxB1LrrREJj_hOkBGwYaHGmfycIwbICWo-dQ/w640-h288/2.png" width="640" /></a></div><br /><p>como ven en la foto hay sebe claramente la direccion del byte a modificar lo encontraran como 00 pero ustedes le ponen 01...ya que lo tenemos activado les dejo el codigo del generador de contraseñas</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;keygen crackme1 de Dyablo&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;marquee&gt;keygen crackme1 de Dyablo ...::::By Flamer::::...&lt;/marquee&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
Nombre:&lt;input type="text" id="nom" size="40" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
Serial:&amp;nbsp;&amp;nbsp;&amp;nbsp;&amp;nbsp;&lt;input type="text" id="pass" size="40" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Generar" onclick="generar(0)"&gt;
&lt;input type="button" value="Limpiar" onclick="limpiar()"&gt;
&lt;/center&gt;
&lt;script&gt;

function generar(y)
{
   let largo,nick=document.getElementById("nom").value
   
   
   if(nick.length&gt;=4 &amp;&amp; nick.length&lt;=10)
   {
     largo=nick.length
	 c0=(largo*125)+6
	 c1=((largo*30)+15)*3
	 c2=nick.substr(2,2) 

	  document.getElementById("pass").value=c0.toString() + "-" + c1.toString() +c2.toUpperCase()
   }
   else
   {
      alert("El nombre debe contener 4 a 10 digitos")	  
   }
   
   
}

function limpiar()
{
   document.getElementById("nom").value=""
   document.getElementById("pass").value=""
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>




<p></p><p><br /></p><p>aqui una foto del generador de claves en html y javascript</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhH_UNk622OVOlyvgui4qYlVj8dFwetusI2-EYW94Aj3QksOaAl383C4w8I5EvNWZyjssK6jf8o1xelfiu-_CTkGiFtH937PEsxWrZXA1_FUzFRsTLmE-826hSYdX8HeVxg6aBuzWkvyQjmTwO2yZp8rKqKhShpE47TiZknnh1K34K1NwtDxXW_TBjRtOk/s710/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="198" data-original-width="710" height="178" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhH_UNk622OVOlyvgui4qYlVj8dFwetusI2-EYW94Aj3QksOaAl383C4w8I5EvNWZyjssK6jf8o1xelfiu-_CTkGiFtH937PEsxWrZXA1_FUzFRsTLmE-826hSYdX8HeVxg6aBuzWkvyQjmTwO2yZp8rKqKhShpE47TiZknnh1K34K1NwtDxXW_TBjRtOk/w640-h178/1.png" width="640" /></a></div><p>bueno aqui una foto del reto ya registrado</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiSamiba5K_YogTWvSJwLtU6BhknefBzMAXm7XFuZvqnMzrDSp2RBsynN5WwooqcHHb5kcCrcDaBihBgh8Knt8SboMaOL0JmZKfELk2tF_8kmRBidq3bSeXImfNJznqMxKMM97CRDQKGt54coeCU8qVZR93hOaSvNbWzCuV3NtD5ru9nJKRRzk7Lsix1pg/s323/2.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="241" data-original-width="323" height="239" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiSamiba5K_YogTWvSJwLtU6BhknefBzMAXm7XFuZvqnMzrDSp2RBsynN5WwooqcHHb5kcCrcDaBihBgh8Knt8SboMaOL0JmZKfELk2tF_8kmRBidq3bSeXImfNJznqMxKMM97CRDQKGt54coeCU8qVZR93hOaSvNbWzCuV3NtD5ru9nJKRRzk7Lsix1pg/s320/2.png" width="320" /></a></div><br /><p><br /></p><p>bueno espero les guste y pueden hecharle un vistaso al codigo para que vean como funciona la generacion de la clave saludos Flamer</p><p><br /></p>