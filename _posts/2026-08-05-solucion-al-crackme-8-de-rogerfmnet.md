---
layout: post
title: "Solucion al Crackme 8 de RogerFm.Net"
date: 2026-08-05
---

<p>Hola amigos este es el último reto de la sección de crackmes de la página rogerfm.net, es el último crackme que nos quedaba pendientes y con esto terminamos, este reto tenía tiempo que lo avía solucionado así que&nbsp;empecemos.</p><p>ingresamos un serial al azar y nos arroja lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi4VMGYCsSfVK3uII8TmrrNTpwodorT5aHtWFTcCxoTuyljk2CAzkl0uvnthS-gMantBCCd9Affn6vU2pd36qpg5ejDm43nIcLYuyKXjnlSZrr-plGbys62RsM4RWuXPtxcwFuhgmvJEOCrw1ObmpnHW6TxtvTpjQG2P4ZxX7bhr60L1b_jOZjU0zcKz_Q/s343/Captura%20de%20pantalla%202026-08-04%20183503.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="325" data-original-width="343" height="303" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi4VMGYCsSfVK3uII8TmrrNTpwodorT5aHtWFTcCxoTuyljk2CAzkl0uvnthS-gMantBCCd9Affn6vU2pd36qpg5ejDm43nIcLYuyKXjnlSZrr-plGbys62RsM4RWuXPtxcwFuhgmvJEOCrw1ObmpnHW6TxtvTpjQG2P4ZxX7bhr60L1b_jOZjU0zcKz_Q/s320/Captura%20de%20pantalla%202026-08-04%20183503.png" width="320" /></a></div><br /><p><br /></p><p>Primera mente el reto acepta solo de 1 a 8 dígitos y tenemos que poner como fecha en el ordenador 20/05/1992 para que quede registrado.</p><p>Bueno para generar el serial tomamos digitos al azar de esta cadena</p><p><span style="color: #2b00fe;">0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ</span></p><p>Nota:tome esta cadena porque no tiene dígitos raros, primera mente para generar el serial tomamos el dígito 1 y 7 al azar de la cadena, después para calcular el dígito 3 tenemos que tomar una posición al azar de 0 a 8, en el keygen es de 1 a 9 porque en JavaScript los string empiezan de 0.</p><p>Bueno tenemos la longitud de 0 a 8 y después lo sumamos con el valor ASCII del dígito 1 y verificamos si se encuentra un dígito en la cadena antes mencionada y si se encuentra lo tomamos si no se encuentra el ciclo se repite, eso mismo pasa con el dígito 8 del serial pero esta vez no se suma, se resta y se busca en la cadena si se encuentra algún dígito que restado del valor ASCII del dígito 7 menos la longitud de 0 a 8 y si se encuentra se toma y si no el ciclo se repite.</p><p>Esto mismo pasa con los dígitos 5 y 6... los dígitos 2 y 4 se toman al azar desde la cadena y al dígito 5 se le suma x longitud de 0 a 8 y para calcular el dígito 6 se hace lo mismo, pero a este sele resta, es igual como se hizo anterior mente.</p><p>Bueno el serial del archivo "abc.xyz" que se descarga se toman los dígitos 6,4,8,1 del serial que se pone en el crackme, esos dígitos van adentro del archivo antes mencionado.</p><p>aquí el código del generador de claves</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;&lt;title&gt;Keygen Crackme 8 Rogerfm.Net&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;table border="1" width="1200" style="font-size:30px;color:white;"&gt;
&lt;tr&gt;&lt;td&gt;
&lt;marquee&gt;Keygen Crackme 8 Rogerfm.Net    .....:::::By Hacked Flamer:::::.....&lt;/marquee&gt;
&lt;/td&gt;&lt;/tr&gt;
&lt;/table&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;table border="1" width="600" height="180" style="font-size:20px;text-align:center;color:white;"&gt;
&lt;tr&gt;&lt;td&gt;
&lt;input type="text" id="s1" placeholder="Serial" style="background-color:#4D524A;color:white;font-size:15;text-align:center;"&gt; &lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Descargar Archivo" onclick="downloads()" style="background-color:Gray;color: white;font-size: 10px;font-size:30px;"&gt;
&lt;/td&gt;&lt;/tr&gt;
&lt;/table&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="genera" value="Generar" onclick="generar()"&gt;    &lt;input type="button" value="Detener" onclick="stop()"&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;div style="color:white;font-size:23px"&gt;Debes Cambiar La Fecha De Tu Sistema Operativo a 20/05/1992 Para Que El Crackme Pueda Ser Registrado Y El Archivo abc.xyz Debe Estar En La Misma Carpeta Del Crackme&lt;/div&gt;
&lt;/center&gt;
&lt;script&gt;
let tiempo;
let bytes;
function copiar1() 
{
   document.getElementById("s1").disabled=false;
   let c=document.getElementById('s1'); 
   c.select();
   document.execCommand('copy');
   document.getElementById("s1").disabled=true;
}
//===============================================================
function stop()
{
   clearTimeout(tiempo);
   document.getElementById("genera").disabled=false;
}
//===============================================================
function generar()
{ 
  tiempo=setTimeout(function(){gen()},10);
  document.getElementById("genera").disabled=true;
}
//================================================================
function gen()
{
  let digi   = new Array(8),posicion,sr,a,b,x,y;
  let cadena = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
  let largo  = cadena.length - 1;
   
  posicion = Math.floor(Math.random() * ((largo+1) - 0) + 0);
  digi[1]  = cadena[posicion];
  
  posicion = Math.floor(Math.random() * ((largo+1) - 0) + 0);
  digi[7]  = cadena[posicion];
  
  sr = Math.floor(Math.random()*((9+1)-1)+1);
  a  = digi[1].charCodeAt(0);
  b  = digi[7].charCodeAt(0);
  do
  {
     x = String.fromCharCode(a + sr);
     y = String.fromCharCode(b - sr);
     sr--;
  }
  while((cadena.indexOf(x) == -1) || (cadena.indexOf(y) == -1))
  
  digi[3] = x; 
  digi[8] = y;  
 
  posicion = Math.floor(Math.random() * ((largo+1) - 0) + 0);
  digi[2]  = cadena[posicion];
  
  posicion = Math.floor(Math.random() * ((largo+1) - 0) + 0);
  digi[4]  = cadena[posicion];
  
  sr = Math.floor(Math.random()*((9+1)-1)+1);
  a  = digi[2].charCodeAt(0);
  b  = digi[4].charCodeAt(0);
  do
  {
     x = String.fromCharCode(a + sr);
     y = String.fromCharCode(b - sr);
     sr--;
  }
  while((cadena.indexOf(x) == -1) || (cadena.indexOf(y) == -1))
  
  digi[5] = x; 
  digi[6] = y;  
 
 tiempo=setTimeout(function(){gen()},10);
 
 document.getElementById("s1").value=digi[1] + digi[2] + digi[3] + digi[4] + digi[5] + digi[6] + digi[7] + digi[8];
 bytes=digi[6] + digi[4] + digi[8] + digi[1];
}
function downloads()
{
   const blob = new Blob([bytes], { type: 'application/octet-stream' });
   const enlace = document.createElement('a');
   enlace.href = URL.createObjectURL(blob);
   enlace.download = 'abc.xyz'; 
   enlace.click();
   URL.revokeObjectURL(enlace.href);  
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>







<p></p><p>Si lo quieren probar solo copean el codigo en el bloc de notas y pegan para despues aguardar como "genera.html" aqui una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj-8S65jCUp7u4JeBmi15e0CrNijgeMKnTrTdLoxtsjS88GVGcuOegi4FvJzB1_aIj1zkUGqbOXpZh9ZeTwfs_gKS_XmX1sl6NtX9UdbnKqe-wedUyu-_F_Cjy1xcolKdecVecJA42f2lIE_UCxPgRefAtwjx_uRlPVSW-PuIXC9U5x8FcT2b9s-LtUKKE/s1720/Captura%20de%20pantalla%202026-08-04%20183001.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="632" data-original-width="1720" height="237" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj-8S65jCUp7u4JeBmi15e0CrNijgeMKnTrTdLoxtsjS88GVGcuOegi4FvJzB1_aIj1zkUGqbOXpZh9ZeTwfs_gKS_XmX1sl6NtX9UdbnKqe-wedUyu-_F_Cjy1xcolKdecVecJA42f2lIE_UCxPgRefAtwjx_uRlPVSW-PuIXC9U5x8FcT2b9s-LtUKKE/w640-h237/Captura%20de%20pantalla%202026-08-04%20183001.png" width="640" /></a></div><br /><p>Damos clic en generar y luego detener y descargamos el archivo para después aguardar en el mismo lugar del crackme y copeamos el serial dado para después pegarlo en el crackme y nos arroja lo siguiente.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi3wvODCY1zjN-ovL1i7oLWtCCuSanopYFME1gWycNjfjPyLflmiQwU5PhbBSerfklaQR3w4_YLk93ZS4R1kPqVcufodN5xk6dJ6j6W10gmIBnI3g9By8PIGAcmX30fPx2PbpToB1U5bKNa6WN7e88EalugnptGlX1lSpcngcBySVBQOmEpgY2US4u1z7o/s679/Captura%20de%20pantalla%201992-05-20%20171147.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="189" data-original-width="679" height="111" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi3wvODCY1zjN-ovL1i7oLWtCCuSanopYFME1gWycNjfjPyLflmiQwU5PhbBSerfklaQR3w4_YLk93ZS4R1kPqVcufodN5xk6dJ6j6W10gmIBnI3g9By8PIGAcmX30fPx2PbpToB1U5bKNa6WN7e88EalugnptGlX1lSpcngcBySVBQOmEpgY2US4u1z7o/w400-h111/Captura%20de%20pantalla%201992-05-20%20171147.png" width="400" /></a></div><br /><p>Bueno creo que eso es todo por hoy otra cosa no me adentro tanto en el debugger x32dbg, ya que como digo son soluciones y explico como funcionan los retos, no explico como traceo el crackme, ni pongo imágenes del desensamblado por miedo a que me quiten el blog, son soluciones y explicó como funciona.</p><p>En fin espero les haya gustado saludo flamer</p><p><br /></p>