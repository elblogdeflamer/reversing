---
layout: post
title: "Solucion al Crackme de Mek En Delphi"
date: 2026-08-11
---

<p>Hola amigos hoy veremos la solución del crackme de Mek y si se preguntan quien es Mek era un forero del foro el hacker.net también llamado Señor Patata así lo mienta rojodos en un hilo del foro, su crackme lo encontré en dicho foro y esta fácil de resolver y entretenido bueno para pasar el rato, bueno empecemos aquí una foto del reto.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEil9QSxuOlWicIYkuPdUxvibjUnM2Zj3acKcNbPg-uUokV7GxJBlaz0tvxJuonkdKKfXxswt431m-YrzhPdVwHdAtKPknzdSrKtRl-qf33hnzLV1A8gmLYDB50F_pH-Pv6fILAuSaHdN1LokfFMglB3H0wPL-CYnVc9s5PaSufgQRpo_dlZ0PE0GeaN4II/s732/Captura%20de%20pantalla%202026-08-11%20143720.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="354" data-original-width="732" height="194" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEil9QSxuOlWicIYkuPdUxvibjUnM2Zj3acKcNbPg-uUokV7GxJBlaz0tvxJuonkdKKfXxswt431m-YrzhPdVwHdAtKPknzdSrKtRl-qf33hnzLV1A8gmLYDB50F_pH-Pv6fILAuSaHdN1LokfFMglB3H0wPL-CYnVc9s5PaSufgQRpo_dlZ0PE0GeaN4II/w400-h194/Captura%20de%20pantalla%202026-08-11%20143720.png" width="400" /></a></div><p>Para empezar el campo nombre debe contener 10 dígitos o más, si contiene menos nos saca del programa.</p><p>Ahora aquí es donde está el chico bueno o mejor dicho el corazón del crackme donde hace la magia</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00408408 | 8B55 FC                  | mov edx,dword ptr ss:[ebp-4]               | [ebp-04]:"polokolomes"
0040840B | 0FB6541A FF              | movzx edx,byte ptr ds:[edx+ebx-1]          |
00408410 | 33C2                     | xor eax,edx                                |
00408412 | 03C3                     | add eax,ebx                                |
00408414 | 50                       | push eax                                   |
00408415 | 8D45 FC                  | lea eax,dword ptr ss:[ebp-4]               | [ebp-04]:"polokolomes"
</code></pre></div>





<p></p><p>Lo que hace es tomar dígito por dígito del campo nombre (que tiene que ser mayor a 10 dígitos) lo xorea con la longitud del campo nombre y después le suma la posición del dígito si es el 1 o 2 o 3 según en la vuelta que vaya y con longitud del nombre me refiero a el número de dígitos del campo en este caso "polokolomes" tiene 11 dígitos de longitud.</p><p>Bueno aquí les dejo una foto del generador de claves</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjmXJt-JRGcnUX1b-quRnVUk7XcX0Xvd1hyCwJllBRkUxLpgCz56Uuz-au0rm1w88qEsZb9p_Mj0mq31RF1JEnuJtj76kjch92pzOdPaaNzzZdQ8Yqd_H9INMZB5B0h_hvMOeaVZp-APb8Errj3y52xD7OtYXxADafdpSl2nQa44i4j0tieYIqKvhUtw8M/s1010/Captura%20de%20pantalla%202026-08-11%20145052.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="217" data-original-width="1010" height="138" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjmXJt-JRGcnUX1b-quRnVUk7XcX0Xvd1hyCwJllBRkUxLpgCz56Uuz-au0rm1w88qEsZb9p_Mj0mq31RF1JEnuJtj76kjch92pzOdPaaNzzZdQ8Yqd_H9INMZB5B0h_hvMOeaVZp-APb8Errj3y52xD7OtYXxADafdpSl2nQa44i4j0tieYIqKvhUtw8M/w640-h138/Captura%20de%20pantalla%202026-08-11%20145052.png" width="640" /></a></div><br /><p>aqui el codigo por si lo quieren probar</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;marquee style="color:white;font-size:30;"&gt;Generador De Claves Del Crackme De MEK En Delphi  ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;input type="text" id="nombre" placeholder="Entrada" size="50px" style="background-color:DarkSlateGray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copiar" onclick="copiar1()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="text" id="pass" placeholder="Salida" size="50px" style="background-color:DarkSlateGray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copiar" onclick="copiar2()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="g" value="Generar" onclick="generar()"&gt;
&lt;input type="button" id="a" value="Automatico" onclick="autoni()"&gt;
&lt;input type="button" id="c" value="Limpiar" onclick="cleare()"&gt;
&lt;/center&gt; 
&lt;script&gt;
let tiempo;
function copiar1() 
{
   let c=document.getElementById('nombre'); 
   c.select();
   document.execCommand('copy');
}
function copiar2() 
{
   let c=document.getElementById('pass'); 
   c.select();
   document.execCommand('copy');
}
function generar()
{
   let nom = document.getElementById("nombre").value;
   if(nom.length&gt;=10)
   {
      document.getElementById("pass").value=coder(nom);
   }
   else
   {
      alert("Error El Nombre Debe Contener 10 o Mas Digitos Menos No");
   }
}
function cleare()
{
   document.getElementById("nombre").value="";
   document.getElementById("pass").value="";
}
function autoni()
{
   if(document.getElementById("a").value=="Automatico")
   {
      document.getElementById("a").value="Detener";
      document.getElementById("g").disabled=true;	
      document.getElementById("c").disabled=true;	  
      tiempo=setTimeout("auto()",10);	  
   }
   else
   {
      document.getElementById("a").value="Automatico"; 
      document.getElementById("g").disabled=false;	
      document.getElementById("c").disabled=false;	
      clearTimeout(tiempo);
   }
}
function auto()
{
   let cadena = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
   let largo  = cadena.length - 1;
   let x,posi,nom="";
   let lar = Math.floor(Math.random() * (30 - 10 + 1)) + 10;
   
   for(x=0;x&lt;lar;x++)
   {
      posi=Math.floor(Math.random() * (largo - 0 + 1)) + 0;
      nom+=cadena[posi];
   }
   
   document.getElementById("nombre").value=nom;
   document.getElementById("pass").value=coder(nom); 
   
   tiempo=setTimeout("auto()",10);   
}
function coder(nom)
{
   // Tu secuencia hexadecimal original
   let x,codigo="",digi;
   
   for(x=0;x&lt;nom.length;x++)
   {
      digi=nom[x].charCodeAt(0);
      digi=(digi ^ nom.length) + (x+1);
      codigo+=digi.toString(16);
   }
   
// Ejecutar e imprimir el resultado
   let resultado = Texto(codigo);
   return resultado;
}
function Texto(cadenaHex) 
{
    // 1. Tabla completa de caracteres de la página de códigos CP437 (0x00 a 0xFF)
    const Symbols = 
        "\0☺☻♥♦♣♠•◘○◙♂♀♪♫☼►◄↕‼¶§▬↨↑↓→←∟↔▲▼" +
        " !\"#$%&amp;'()*+,-./0123456789:;&lt;=&gt;?" +
        "@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_" +
        "`abcdefghijklmnopqrstuvwxyz{|}~⌂" +
        "ÇüéâäàåçêëèïîìÄÅÉæÆôöòûùÿÖÜ¢£¥₧ƒ" +
        "áíóúñÑªº¿⌐¬½¼¡«»░▒▓│┤╡╢╖╕╣║╗╝╜╛┐" +
        "└┴┬├─┼╞╟╚╔╩╦╠═╬╧╨╤╥╙╘╒╓╫╪┘┌█▄▌▐▀" +
        "αßΓπΣσµτΦΘΩδ∞φε∩≡±≥≤⌠⌡÷≈°∙·√ⁿ²■ ";

    // 2. Limpiar los espacios en blanco
    const cadenaLimpia = cadenaHex.replace(/\s+/g, '');
    
    // 3. Extraer las parejas hexadecimales
    const parejas = cadenaLimpia.match(/.{1,2}/g);
    if (!parejas) return "";

    // 4. Mapear cada byte con su símbolo correspondiente en la tabla antigua
    let resultado = "";
    for (let i = 0; i &lt; parejas.length; i++)
    {
        const valorDecimal = parseInt(parejas[i], 16);
        // Asegurarnos de que el índice esté dentro del rango de la tabla (0-255)
        if (valorDecimal &gt;= 0 &amp;&amp; valorDecimal &lt; 256)
	{
            resultado += Symbols[valorDecimal];
        }
    }
    return resultado;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;<span style="font-family: Times New Roman;"><span style="white-space: normal;">
</span></span></code></pre></div>  
  
  


<p></p><p>Si me preguntan por qué algo tan sencillo ocupa un programa tan grande es porque para empezar tiene 3 botones el limpiar, el automático y el generar.... El limpiar no ocupa mucho código, pero lo demás si y más ya que el crackme el serial da dígitos raros y si se preguntan eso que tiene que ver pues les explico, no es lo mismo presionar&nbsp; Alt+1 que imprimir dicho carácter desde un programa... ya que si lo haces desde un programa te da un cuadrito ejemplo:</p><p>Si presionó Alt+1 me da esto <span style="color: red; font-size: x-large;">☺</span>, pero si lo hago desde un programa pasa esto imagen:</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh2P__pNto-tUU4UYiyuwe-CFdFcKJAqY95We94Oveu9yj2njEWXm61-DiNW_m68rsq7PVnkuiL17cpo3ao8SuQNVbMgHO3EuwisHHhyphenhyphenE9uWKaZyB853OzbwGUVwspNoVY1-n110-i1CtCE53YM2ClxUemRxRxdlKmJ-QZ7uuI5Sjq7r3dlqSovjoWOQtw/s533/Captura%20de%20pantalla%202026-08-11%20150013.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="133" data-original-width="533" height="160" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh2P__pNto-tUU4UYiyuwe-CFdFcKJAqY95We94Oveu9yj2njEWXm61-DiNW_m68rsq7PVnkuiL17cpo3ao8SuQNVbMgHO3EuwisHHhyphenhyphenE9uWKaZyB853OzbwGUVwspNoVY1-n110-i1CtCE53YM2ClxUemRxRxdlKmJ-QZ7uuI5Sjq7r3dlqSovjoWOQtw/w640-h160/Captura%20de%20pantalla%202026-08-11%20150013.png" width="640" /></a></div><br />Bueno aqui la imagen del mensaje de correcto<p></p><p><br /></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiz81CwT2Yu2DNCJDEaPDm02sPPbaE_WkXFpC0lCrmjjhUyuW_gQcS-PhuTBVqvqoiNkae4mRW8dhLKYCo7ZBe02n9lGlzKrDNEAQSK1_0Uv1uRslQxIiFkVPRcc6j8zgW24PeoQMriwRC6JNv-CBhGfi1xnPrd-l3YkN1MdH8nU-xDLDt2UqKkMacCDNo/s422/Captura%20de%20pantalla%202026-08-11%20150448.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="344" data-original-width="422" height="261" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiz81CwT2Yu2DNCJDEaPDm02sPPbaE_WkXFpC0lCrmjjhUyuW_gQcS-PhuTBVqvqoiNkae4mRW8dhLKYCo7ZBe02n9lGlzKrDNEAQSK1_0Uv1uRslQxIiFkVPRcc6j8zgW24PeoQMriwRC6JNv-CBhGfi1xnPrd-l3YkN1MdH8nU-xDLDt2UqKkMacCDNo/s320/Captura%20de%20pantalla%202026-08-11%20150448.png" width="320" /></a></div><br /><p>Bueno creo que eso es todo saludos Flamer y hasta la próxima y saludos a todos los CrackSLatinoS [CLS] en especial a <span style="color: #2b00fe;">Ricardo</span>,<span style="color: #2b00fe;">Neutrino </span>que acabó de leer su tutorial del crackme 6 de RogerFm.Net, también a <span style="color: #2b00fe;">apuromafo </span>que me ayudo en algunos crackmes de la página hbh.sh el cual el primero era muy sencillo y no veía la solución por siego jajaja y tambien a <span style="color: #2b00fe;">tincopasan </span>y a todos los demas de la lista saludos</p><p><br /></p>