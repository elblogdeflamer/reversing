---
layout: post
title: "Solucion del Crackme De DiS[IP]"
date: 2026-10-08
---

<p>Hola amigos soy flamer de nuevo ahora veremos la solución del crackme de DiS[IP], es algo sencillo, pero divertido este reto lo mire en un tutorial de neutrino pero el explicaba otra cosa yo explicaré la solución y su generador de claves</p><p>bueno aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEisbJN6MLgTE78j3x6UUiH7gTQXntIQUavxPIaD3KBBLo4fN7AlJrxliJLnREVEE6pYUzb5UXHs8tBcjbBZySGXFNTI_e0NL4xxi3cVu9pFjrL9v_Cai7XeHian41XBHHwY_nxKWDO3lLvGRz2NsFTpv8pjZ-o7B4iGDSxcmNG7g_si-pFIDVTbFm0ZYGQ/s268/Captura%20de%20pantalla%202026-10-08%20072005.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="125" data-original-width="268" height="125" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEisbJN6MLgTE78j3x6UUiH7gTQXntIQUavxPIaD3KBBLo4fN7AlJrxliJLnREVEE6pYUzb5UXHs8tBcjbBZySGXFNTI_e0NL4xxi3cVu9pFjrL9v_Cai7XeHian41XBHHwY_nxKWDO3lLvGRz2NsFTpv8pjZ-o7B4iGDSxcmNG7g_si-pFIDVTbFm0ZYGQ/s1600/Captura%20de%20pantalla%202026-10-08%20072005.png" width="268" /></a></div><br /><p>Así que primero buscamos las string y encontramos esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgUDgzBZBS53O9iuBbwIpabDujlE-9LgsOYqiA9l601fNG4WluGK-S-q3fAOR4R2Ra6j7hYNIexs635Xfrn5fjrIDNMrWnkqV0m58cA3z_Q_C7MXcvl3BCZ54xT2ByF1qG6ItX-x2GqyoqpXRO9eY7FHXMbU3Zt2zH8ZKiDc2oCnNPDBsOWrkiBwIMHeI/s765/Captura%20de%20pantalla%202026-10-08%20072057.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="152" data-original-width="765" height="80" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgUDgzBZBS53O9iuBbwIpabDujlE-9LgsOYqiA9l601fNG4WluGK-S-q3fAOR4R2Ra6j7hYNIexs635Xfrn5fjrIDNMrWnkqV0m58cA3z_Q_C7MXcvl3BCZ54xT2ByF1qG6ItX-x2GqyoqpXRO9eY7FHXMbU3Zt2zH8ZKiDc2oCnNPDBsOWrkiBwIMHeI/w400-h80/Captura%20de%20pantalla%202026-10-08%20072057.png" width="400" /></a></div><br /><p>Así que damos doble clic en el mensaje correcto y nos lleva a esta zona</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjfo2YqZvgNta2cIhCuCZZr24mgLAHy0Lry_Jslw6Z8fmJhYY7OhlTYPfBoH7GYqHtHzs8Ynogk19PcbeVHtsNZicFVgGy0db2r0G3saEu5ds1Tr1tLIZHw2QiOx_sg_G0QJBoSfa8uI8GTdWaL_7_SDJ-NN7pYDYGasqRaVVug4Ry6Q1yreGRB_CejfiQ/s1444/Captura%20de%20pantalla%202026-10-08%20072247.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="755" data-original-width="1444" height="167" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjfo2YqZvgNta2cIhCuCZZr24mgLAHy0Lry_Jslw6Z8fmJhYY7OhlTYPfBoH7GYqHtHzs8Ynogk19PcbeVHtsNZicFVgGy0db2r0G3saEu5ds1Tr1tLIZHw2QiOx_sg_G0QJBoSfa8uI8GTdWaL_7_SDJ-NN7pYDYGasqRaVVug4Ry6Q1yreGRB_CejfiQ/s320/Captura%20de%20pantalla%202026-10-08%20072247.png" width="320" /></a></div><br /><div>Así que ingresamos un nombre yo ingresare "polo" y como serial "123456" y vemos que toma el primer digito del campo nombre que es "p" que su valor en hexadecimal es 70 después pregunta si el dígito tomado vale 5A, 7A y 39 en hexadecimal y si es así sele resta 1.</div><div><br /></div><div>Después en la línea 00401127 suma el registro eax más 61 en hexadecimal y en la línea 0040112A junta 61 y 70 en el registro EBX quedando así 00006170 y en la línea 0040112D&nbsp; le suma 1 al primer dígito que es "P" quedando el registro EBX 00006171 para después tomas 2 dígitos del campo del serial y los almacena en el registro ecx que es 3231 y en la línea 0040113A pregunta si bx y cx son iguales y si no te manda al cartelito incorrecto aquí les dejo una foto</div><p><br /></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrYB3bSNmLJ68lTS186TVZ4ojQ0_Z1q6aq2PyKcNwj0rTOwnb4ydVMfa9K-HcyIFLSt0p-IS-lL87amg5zPO_dwbfa-86ekxnNm6_imGhusqMo63FPix4JB5lHGWEoEIJ5MLHTEa7TEiGTcOlRR5LGF6vUeHSxMwbXlfyKLE7gdVkHALFk9qk-7CRRyWM/s1787/Captura%20de%20pantalla%202026-10-08%20074428.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="721" data-original-width="1787" height="161" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrYB3bSNmLJ68lTS186TVZ4ojQ0_Z1q6aq2PyKcNwj0rTOwnb4ydVMfa9K-HcyIFLSt0p-IS-lL87amg5zPO_dwbfa-86ekxnNm6_imGhusqMo63FPix4JB5lHGWEoEIJ5MLHTEa7TEiGTcOlRR5LGF6vUeHSxMwbXlfyKLE7gdVkHALFk9qk-7CRRyWM/w400-h161/Captura%20de%20pantalla%202026-10-08%20074428.png" width="400" /></a></div><br /><p>Y se repite el ciclo después toma el segundo dígito del campo nombré y eax va aumentando de valor así que en la línea 00401127 eax valdrá 1 + 61 dará 62 y luego tomara los siguientes 2 dígitos del serial y los comparara y así sucesivamente bueno les dejo el código del ensamblado</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">004010FE | 33C0                     | xor eax,eax                                    |
00401100 | 33DB                     | xor ebx,ebx                                    |
00401102 | 33C9                     | xor ecx,ecx                                    |
00401104 | A3 39304000              | mov dword ptr ds:[403039],eax                  |
00401109 | 33DB                     | xor ebx,ebx                                    |
0040110B | 8A98 14304000            | mov bl,byte ptr ds:[eax+403014]                | eax+403014:"lo"
00401111 | 80FB 5A                  | cmp bl,5A                                      | 5A:'Z'
00401114 | 75 02                    | jne creakme.401118                             |
00401116 | FECB                     | dec bl                                         |
00401118 | 80FB 7A                  | cmp bl,7A                                      | 7A:'z'
0040111B | 75 02                    | jne creakme.40111F                             |
0040111D | FECB                     | dec bl                                         |
0040111F | 80FB 39                  | cmp bl,39                                      | 39:'9'
00401122 | 75 02                    | jne creakme.401126                             |
00401124 | FECB                     | dec bl                                         |
00401126 | 50                       | push eax                                       |
00401127 | 83C0 61                  | add eax,61                                     |
0040112A | 02F8                     | add bh,al                                      |
0040112C | 58                       | pop eax                                        |
0040112D | 80C3 01                  | add bl,1                                       |
00401130 | 66:8B0C45 1A304000       | mov cx,word ptr ds:[eax*2+40301A]              | eax*2+40301A:"mcpd"
00401138 | 40                       | inc eax                                        |
00401139 | 50                       | push eax                                       |
0040113A | 66:3BD9                  | cmp bx,cx                                      |
0040113D | 75 37                    | jne creakme.401176                             |
0040113F | 8305 39304000 01         | add dword ptr ds:[403039],1                    |
00401146 | 58                       | pop eax                                        |
00401147 | 3B05 25304000            | cmp eax,dword ptr ds:[403025]                  |
0040114D | 75 BA                    | jne creakme.401109                             |
0040114F | 50                       | push eax                                       |
</code></pre></div>






<p></p><p>Ahora el código del generador de claves</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme DiS[IP] ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Generador De Claves Del Crackme DiS[IP] ...:::Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&lt;/label&gt;
&lt;input type="text" id="nom" size='30' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial Nivel:&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()" id="boton1"&gt;
&lt;/center&gt;
&lt;script&gt;
function copiar1() 
{
   let c=document.getElementById('nom'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function copiar2() 
{
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{
   let nick=document.getElementById("nom").value;
   let x,digi,s=97,clave="";
   
   for(x=0;x&lt;nick.length;x++)
   {
      digi=nick[x].charCodeAt(0);
      if(digi==122 || digi==90 || digi==57)
      {
         digi--;
      }
      digi++;
      clave=clave + String.fromCharCode(digi) + String.fromCharCode(s);
      s++;
   }
   document.getElementById("pass").value=clave;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>



<p></p><p>Aquí una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh_aRPFnuAbrSz0eI3ILZwgDTjAh5cLWpaI17U9rnA31cN2aIdBFN4hzOn8ynsdICDWi7QW2GCsIv0lDbzX96BahLa8n415ElmYR0NXfDIPylWh7xHrN3uMvSTc_sXoZSieCTSOnnYrfezjG4elzHXKw0qYo9tXxt_C_-oKwoxV01ujxZtSkh6ZaGApOik/s972/Captura%20de%20pantalla%202026-10-08%20080918.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="233" data-original-width="972" height="96" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh_aRPFnuAbrSz0eI3ILZwgDTjAh5cLWpaI17U9rnA31cN2aIdBFN4hzOn8ynsdICDWi7QW2GCsIv0lDbzX96BahLa8n415ElmYR0NXfDIPylWh7xHrN3uMvSTc_sXoZSieCTSOnnYrfezjG4elzHXKw0qYo9tXxt_C_-oKwoxV01ujxZtSkh6ZaGApOik/w400-h96/Captura%20de%20pantalla%202026-10-08%20080918.png" width="400" /></a></div><p><br /></p><p>Solo copean el código en el bloc de notas y aguardan como "genera.html" y lo ejecutan y ponemos como nombre "polo" y nos da el siguiente serial "qapbmcpd" y lo ponemos en el crackme y nos arroja esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh4ZEDVhhLp_42Kp2PhuNQpag-bhgjkMyvOxDHEqNQlYfLkDuaN1ZEwWGL68gFih0us8dtGWN74Yq_92ZBsOAA_49QQzeSw0l1Svig69jsJxC31cBGsP3VPwgwiOAAnkfnaAqANO1MnG24ZXaKP0v745X7BoRvNOrSw1WxXk1GHF206BO4NHewFf9xzh7o/s281/Captura%20de%20pantalla%202026-10-08%20081131.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="257" data-original-width="281" height="257" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh4ZEDVhhLp_42Kp2PhuNQpag-bhgjkMyvOxDHEqNQlYfLkDuaN1ZEwWGL68gFih0us8dtGWN74Yq_92ZBsOAA_49QQzeSw0l1Svig69jsJxC31cBGsP3VPwgwiOAAnkfnaAqANO1MnG24ZXaKP0v745X7BoRvNOrSw1WxXk1GHF206BO4NHewFf9xzh7o/s1600/Captura%20de%20pantalla%202026-10-08%20081131.png" width="281" /></a></div><div><br /></div>Bueno creo que eso es todo por ahora espero les haya gustado saludo Flamer y hasta la próxima y saludos a neutrino por el tutorial que me mando y todos los crackslatinos<div><br /></div>