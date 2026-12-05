---
layout: post
title: "Solucion Al Crackme #2 De Bocvk"
date: 2026-09-25
---

<p>Hola amigos hoy veremos el crackme 2 de Bocvk el cual es algo sencillo y fue hecho para la lista de crackslatinos en el 2008 aquí lo dice.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiUJR3Z6df2FlXQMSSrSNL-zqK6RL5vZur-ceBa0daxe7iuuKiQ8KR78cbzWBiv_lt6hcSYKnwItEUxp-GATFnjQVdsO_M8McCz_WkiDsr48pKSoaThxdlBBJJJmKjeYghQ7Ue6Df_tpi12AKsVhroLnCFcCGZYgL4rtElhPfql-YSGKDg6rdvMNzJe3c4/s417/Captura%20de%20pantalla%202026-09-25%20135108.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="357" data-original-width="417" height="274" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiUJR3Z6df2FlXQMSSrSNL-zqK6RL5vZur-ceBa0daxe7iuuKiQ8KR78cbzWBiv_lt6hcSYKnwItEUxp-GATFnjQVdsO_M8McCz_WkiDsr48pKSoaThxdlBBJJJmKjeYghQ7Ue6Df_tpi12AKsVhroLnCFcCGZYgL4rtElhPfql-YSGKDg6rdvMNzJe3c4/s320/Captura%20de%20pantalla%202026-09-25%20135108.png" width="320" /></a></div>Es algo viejo, pero entretiene y como dije es algo simple, pero por lo simple se empieza, bueno así que lo abrimos con el x32dbg y buscamos los string<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinh4QAaV9AtmlYyxudNXPAf8p140H8A4jJqKNHmVmX3U8FKx1eYXXhfihPJvjqQBaN7Q6yqws1fPCH9-MkwbZ9kwhCcbULMHe27fXSU-328zFkSFbxBiKZ1z97xwZBRzH1zHBZIk20ysk3bsBiybTryTtuzXgoAGNYSXne1psTtINFJLeBEJzVaDtYDe4/s1098/Captura%20de%20pantalla%202026-09-25%20135234.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="162" data-original-width="1098" height="94" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEinh4QAaV9AtmlYyxudNXPAf8p140H8A4jJqKNHmVmX3U8FKx1eYXXhfihPJvjqQBaN7Q6yqws1fPCH9-MkwbZ9kwhCcbULMHe27fXSU-328zFkSFbxBiKZ1z97xwZBRzH1zHBZIk20ysk3bsBiybTryTtuzXgoAGNYSXne1psTtINFJLeBEJzVaDtYDe4/w640-h94/Captura%20de%20pantalla%202026-09-25%20135234.png" width="640" /></a></div><br /><div>Hay vemos el mensaje correcto y el incorrecto, así que damos clic en el correcto y nos lleva a la siguiente zona</div><div><br /></div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgPtwuPWhl6LeF63EN0pgWiflrpwQugVDI8SJFrMIfqQ5t9AiQJyylJ8WoGiYDMaBIaxO2kNf5pI1NXni68uy0QhbGmVt05vpHOd6_biAVuivk9EAczw7yGzU4Xj5Nc7n_2vGnekoUlm8kQC0OIn5Cc5syIZnrcgfzcI5lH8P9cz-H9pnB3Xin5bsYLT7U/s1343/Captura%20de%20pantalla%202026-09-25%20135505.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="648" data-original-width="1343" height="193" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgPtwuPWhl6LeF63EN0pgWiflrpwQugVDI8SJFrMIfqQ5t9AiQJyylJ8WoGiYDMaBIaxO2kNf5pI1NXni68uy0QhbGmVt05vpHOd6_biAVuivk9EAczw7yGzU4Xj5Nc7n_2vGnekoUlm8kQC0OIn5Cc5syIZnrcgfzcI5lH8P9cz-H9pnB3Xin5bsYLT7U/w400-h193/Captura%20de%20pantalla%202026-09-25%20135505.png" width="400" /></a></div><br /><p>Como vemos el serial tiene que ser mayor a 9 dígitos, así que yo ingrese "1234567890" que son 10 dígitos y solo tomo los 9...así que nos detenemos en el CALL de la línea 004010B1 y vemos lo siguiente.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjS6LqjS6gdoO1h2RT7AF9sxyLG9hu1q7m0AgMY7VB5ouyvzeMobKaW_Ygs1J2PgsMCFagy3Ahsh3Gke-r-JE4rKT1u07FKYrW3z-pPRlgiPG05MpS5Q0853Bq-4sdGj-jYIRta6gqdAu8-H6Oa1x6NI2JbN0xqNilOLx8v8no47rKUGnfEOdTZzWn_2WQ/s1377/Captura%20de%20pantalla%202026-09-25%20140053.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="683" data-original-width="1377" height="199" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjS6LqjS6gdoO1h2RT7AF9sxyLG9hu1q7m0AgMY7VB5ouyvzeMobKaW_Ygs1J2PgsMCFagy3Ahsh3Gke-r-JE4rKT1u07FKYrW3z-pPRlgiPG05MpS5Q0853Bq-4sdGj-jYIRta6gqdAu8-H6Oa1x6NI2JbN0xqNilOLx8v8no47rKUGnfEOdTZzWn_2WQ/w400-h199/Captura%20de%20pantalla%202026-09-25%20140053.png" width="400" /></a></div><br /><p>Así que entramos al CALL de esa línea para ver que hace</p><p>
  
  
  
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">0040114A | 33D2                     | xor edx,edx                                    |
0040114C | 33C9                     | xor ecx,ecx                                    |
0040114E | 8B91 30314000            | mov edx,dword ptr ds:[ecx+403130]              | ecx+403130:"123456789"
00401154 | 83F2 08                  | xor edx,8                                      |
00401157 | 8991 58314000            | mov dword ptr ds:[ecx+403158],edx              |
0040115D | 41                       | inc ecx                                        |
0040115E | 3BC8                     | cmp ecx,eax                                    |
00401160 | 74 02                    | je crackme #2.401164                           |
00401162 | EB EA                    | jmp crackme #2.40114E                          |
00401164 | 33D2                     | xor edx,edx                                    |
00401166 | 33C9                     | xor ecx,ecx                                    |
00401168 | 8B91 80314000            | mov edx,dword ptr ds:[ecx+403180]              | ecx+403180:"remoteexe"
0040116E | 83C2 07                  | add edx,7                                      |
00401171 | 8991 A8314000            | mov dword ptr ds:[ecx+4031A8],edx              |
00401177 | 41                       | inc ecx                                        |
00401178 | 3BC8                     | cmp ecx,eax                                    |
0040117A | 74 02                    | je crackme #2.40117E                           |
0040117C | EB EA                    | jmp crackme #2.401168                          |
0040117E | C3                       | ret                                            |<span style="font-family: Times New Roman;"><span style="white-space: normal;">
</span></span></code></pre></div>  
  
  
  
  
  
  
  
  
  
  
  <p></p><p>Como vemos toma el serial ingresado y xorea cada dígito de este con 8 para después aguardarlo en una posición de memoria y después suma 7 a cada dígito de la palabra "remoteexe" y lo aguarda en una posición de memoria.</p><p>Después entramos al CALL de la dirección 004010C0 y vemos lo siguiente</p><p>
  
  
  
  
  
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00401180 | 55                       | push ebp                                       |
00401181 | 8BEC                     | mov ebp,esp                                    |
00401183 | 56                       | push esi                                       |
00401184 | 8B4D 08                  | mov ecx,dword ptr ss:[ebp+8]                   |
00401187 | 8B55 0C                  | mov edx,dword ptr ss:[ebp+C]                   |
0040118A | 33F6                     | xor esi,esi                                    |
0040118C | 8A040E                   | mov al,byte ptr ds:[esi+ecx]                   |
0040118F | 3A0416                   | cmp al,byte ptr ds:[esi+edx]                   |
00401192 | 75 10                    | jne crackme #2.4011A4                          |
00401194 | 83C6 01                  | add esi,1                                      |
00401197 | 84C0                     | test al,al                                     |
00401199 | 75 F1                    | jne crackme #2.40118C                          |
0040119B | 8D440E FF                | lea eax,dword ptr ds:[esi+ecx-1]               |
0040119F | 2B45 08                  | sub eax,dword ptr ss:[ebp+8]                   |
004011A2 | EB 02                    | jmp crackme #2.4011A6                          |
004011A4 | 33C0                     | xor eax,eax                                    |
004011A6 | 5E                       | pop esi                                        |
004011A7 | C9                       | leave                                          |
004011A8 | C2 0800                  | ret 8                                          |<span style="font-family: Times New Roman;"><span style="white-space: normal;">
</span></span></code></pre></div>  
  
  
  
  
  
  
  
  
  
  
  
  <p></p><p>Aquí en este pedazo de código vemos que compara digito por dígito del serial que ingresamos(el string que se obtuvo del xoreo) y la suma de la palabra "remoteexe" y si son iguales los resultados nos dirige al mensaje correcto</p><p>Aquí un código en HTML y JavaScript</p><p>
  
  
  
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Serial Me Serial Me Crackme #2 De Bocvk  ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Serial Me Crackme #2 De Bocvk   ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()" id="boton1"&gt;
&lt;/center&gt;
&lt;script&gt;
function copiar() 
{
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{
   let cadena="remoteexe";
   let x,clave="";
   
   for(x=0;x&lt;cadena.length;x++)
   {
      digi=cadena[x].charCodeAt(0);
      digi=digi + 7;
      digi=digi ^ 8;
      clave+=String.fromCharCode(digi);
   }
   document.getElementById("pass").value=clave;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div> 
  
  
  
 <p></p><p>Aquí una foto con la clave correcto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihyphenhyphenGVpvAy8uepS7tp8G37yPSu5Bi1NN3T3RY5H2Gp6WRH0WuIS7x81_FwkEzE1BnA_acN9x-6fx6M6z-k-YvnzbqOdXfK6u9-99uf_jj0H4xVjl9loo-6Y1pzDsQjZdOSq5RVy6b5fUAVr_wqsHD6b3jH6rwTxoQnN9eyQxhNqIA7iTPDvv7IsvpMaSX8/s949/Captura%20de%20pantalla%202026-09-25%20141300.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="195" data-original-width="949" height="83" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihyphenhyphenGVpvAy8uepS7tp8G37yPSu5Bi1NN3T3RY5H2Gp6WRH0WuIS7x81_FwkEzE1BnA_acN9x-6fx6M6z-k-YvnzbqOdXfK6u9-99uf_jj0H4xVjl9loo-6Y1pzDsQjZdOSq5RVy6b5fUAVr_wqsHD6b3jH6rwTxoQnN9eyQxhNqIA7iTPDvv7IsvpMaSX8/w400-h83/Captura%20de%20pantalla%202026-09-25%20141300.png" width="400" /></a></div><br /><p>Asi que la clave es&nbsp; "qd|~sddwd"&nbsp; y el reto nos arroja el mensaje correcto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhymTp8DRMteNQtUtJd7aD6WxcQ8NlKVFpbYOUGhq-M2yh6qcEEgRHxIGmg3EZ-x6y-57qqfy1OsSTNQLR5LFPjYthZ38HCrIe87q2cFymLfRpPHFry7MfJr4_bimdTWKPiC3mrRaBbmgh9qyP7RydzqvboKYED12y0zwEOzwe074YwCEcA-bepoqNb6_0/s455/Captura%20de%20pantalla%202026-09-25%20141422.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="301" data-original-width="455" height="212" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhymTp8DRMteNQtUtJd7aD6WxcQ8NlKVFpbYOUGhq-M2yh6qcEEgRHxIGmg3EZ-x6y-57qqfy1OsSTNQLR5LFPjYthZ38HCrIe87q2cFymLfRpPHFry7MfJr4_bimdTWKPiC3mrRaBbmgh9qyP7RydzqvboKYED12y0zwEOzwe074YwCEcA-bepoqNb6_0/s320/Captura%20de%20pantalla%202026-09-25%20141422.png" width="320" /></a></div><br /><p>Bueno espero les haya gustado saludos Flamer y ya solo nos queda el primer crackme de Bocvk por publicar la solución y seguiremos con los de la serie de enigmagroup</p><p><br /></p></div>