---
layout: post
title: "Generador De Claves Del Crackme $Edu$"
date: 2025-08-29
---

Hola amigos hoy les dejare el codigo del generador de claves del crackme de Edu... este crackme se presento en el foro hace mucho tiempo&nbsp;<div><br /></div><div>aqui una foto de el</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgIKhWg2urTwaXIf9ONk3aoLwvLwKMP08a4ywkKiCgPkSctcDE5R9jMgZDvNRh26acOPaleAWTilWGoWestzaNZowy2pADQKbsaY9CEXnhrEzjTRb2U-Wsp6qWQuCcmL2F5_ZCb71aoxigxHpMQhumxCdPhVzjwjwA2Njz2LQI_g47SFNGg6y4-AQ5RlMg/s435/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="304" data-original-width="435" height="280" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgIKhWg2urTwaXIf9ONk3aoLwvLwKMP08a4ywkKiCgPkSctcDE5R9jMgZDvNRh26acOPaleAWTilWGoWestzaNZowy2pADQKbsaY9CEXnhrEzjTRb2U-Wsp6qWQuCcmL2F5_ZCb71aoxigxHpMQhumxCdPhVzjwjwA2Njz2LQI_g47SFNGg6y4-AQ5RlMg/w400-h280/1.png" width="400" /></a></div>El campo nombre debe tener la misma longitud de caracteres que la contraseña y a cada digito del nombre le suma 5 en su valor ascii.... asi que les dejo el codigo del generador de claves en html y javascript para que lo analizen<div><br /></div><div>
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme Edu ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Crackme edu&lt;/h1&gt;
Nombre:&amp;nbsp&amp;nbsp&amp;nbsp &lt;input type="text" id="nick" size='50' style="text-align:center;"&gt;&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp &lt;input type="text" id="pass" size='50' style="text-align:center;"&gt;&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="102" value="Generar" onclick="genera()"&gt;
&lt;input type="button" id="104" value="Limpiar" onclick="limpia()"&gt;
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
function genera()
{   
 let nom=document.getElementById("nick").value;
 let x=0,digi="",edx=0,clave="";
 
  
 for(x=0;x&lt;nom.length;x++)
 {
    digi=nom.substr(x,1);
    edx=digi.charCodeAt()+5;
    clave+=String.fromCharCode(edx);
 }
 document.getElementById("pass").value=clave.toString(); 
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  
  
  
  
  <br /><div>aqui una foto del reto con el mensaje correcto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhxgd7abDiUotPz99iNgJaLaKyWZUzn0p566CVW-ndGyK-5zrhXg7ZL9ycmJB0u5inqj6iEdNAno9kj-UZrCRhjNbtyl-gg1Kd5GiczYNkBtPKOvZfP3e-B5PzaiesAtuQUVHzlF8TIrd81zsHsmYLgokn9YH-aPk6YMwFDwGIRdxtJQUI0janZ0NlsV-I/s369/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="342" data-original-width="369" height="371" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhxgd7abDiUotPz99iNgJaLaKyWZUzn0p566CVW-ndGyK-5zrhXg7ZL9ycmJB0u5inqj6iEdNAno9kj-UZrCRhjNbtyl-gg1Kd5GiczYNkBtPKOvZfP3e-B5PzaiesAtuQUVHzlF8TIrd81zsHsmYLgokn9YH-aPk6YMwFDwGIRdxtJQUI0janZ0NlsV-I/w400-h371/1.png" width="400" /></a></div><br /><div><br /></div><div>y por haca una foto del generador de claves</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIG-q11hbd5oPd4cgsPF4A0VeBBUD6chDX-bD6M6Zubj1L_2ccofvMbmSVmtQmRlUL6itERkcvoEok5-BEsRAcUDvg60_DlaQmgiQ3d1kd-qOfm-7_4fFiADBjPEkF_m91OBvIQL3wLXmvYsBuMfH-9rMWMzfBRhcJDO3MzmxJTB6C9sjezGpU9uoGX-0/s630/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="208" data-original-width="630" height="212" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIG-q11hbd5oPd4cgsPF4A0VeBBUD6chDX-bD6M6Zubj1L_2ccofvMbmSVmtQmRlUL6itERkcvoEok5-BEsRAcUDvg60_DlaQmgiQ3d1kd-qOfm-7_4fFiADBjPEkF_m91OBvIQL3wLXmvYsBuMfH-9rMWMzfBRhcJDO3MzmxJTB6C9sjezGpU9uoGX-0/w640-h212/1.png" width="640" /></a></div><br /><div>bueno espero les guste y les dejo el codigo para que se den una idea de como funciona este reto, de como genera la clave y puedan probarlo y si se preguntan por que en html con javascript es por que es un lenguaje de texto donde pueden usar el bloc de notas y no un compilador...si lo quieren probar solo copeen y peguen en el blog de notas con la extencion .html en fin saludos Flamer</div><div><br /></div></div><div><br /></div>