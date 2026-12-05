---
layout: post
title: "Generador De Claves Del Reto 5 De La Pagina Rogerfm.net"
date: 2026-03-02
---

<p>Hola amigos hoy les traigo el generador de claves del reto o crackme 5 de la página Rogerfm.net. anteriormente había subido el 4 pues ahora le tocó al 5 me faltan los demás, pronto los subiré.</p><p>Bueno, aquí una foto del reto.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjkjSm2ENXfTl_kywLu2BHpxVaykX7fgUpWjIVx1qqVq1trDXgWEITeq9HOBAsEZ4FQhtYRbTxxrelj4y7L0T51_k_dhQ4m4odIo2tdpc7Oqzg7f0rYVq488i1YWNB2SOYZk9whqrIqCHZEb-Mw2ZeImLBmtZsqw6OMFC5JaXb5_Ar1ZhuagRshMSjw-LI/s320/Captura%20de%20pantalla%202026-03-02%20143136.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="169" data-original-width="320" height="169" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjkjSm2ENXfTl_kywLu2BHpxVaykX7fgUpWjIVx1qqVq1trDXgWEITeq9HOBAsEZ4FQhtYRbTxxrelj4y7L0T51_k_dhQ4m4odIo2tdpc7Oqzg7f0rYVq488i1YWNB2SOYZk9whqrIqCHZEb-Mw2ZeImLBmtZsqw6OMFC5JaXb5_Ar1ZhuagRshMSjw-LI/s1600/Captura%20de%20pantalla%202026-03-02%20143136.png" width="320" /></a></div><br /><p>si ingresamos un nombre y un serial x nos muestra lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjy2a2bfEnWtD21IDeg0JdKmu8f7ltogVr_4qjF6PWohZFxjZ4npxZshhbyOan-2sP-aIpKSkDwvV_9CPVzpInHENYdf_iU148GxvrpfD4i-Rsr7M0ZEZIWGzLF0pwO_OMcVcZcsEtU5zCCLKbtb_MkFGxUiORibicX6PAzmAyyhMxjBAESkfcjmIqjEQI/s356/Captura%20de%20pantalla%202026-03-02%20143307.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="342" data-original-width="356" height="307" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjy2a2bfEnWtD21IDeg0JdKmu8f7ltogVr_4qjF6PWohZFxjZ4npxZshhbyOan-2sP-aIpKSkDwvV_9CPVzpInHENYdf_iU148GxvrpfD4i-Rsr7M0ZEZIWGzLF0pwO_OMcVcZcsEtU5zCCLKbtb_MkFGxUiORibicX6PAzmAyyhMxjBAESkfcjmIqjEQI/s320/Captura%20de%20pantalla%202026-03-02%20143307.png" width="320" /></a></div><br /><p>bueno pues aqui les dejor el codigo del generador de claves</p><p>


</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 5 De Rogerfm.net   ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Crackme 5 De Rogerfm.net   ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="nom" size='50' style="text-align:center;"&gt;&amp;nbsp&amp;nbsp
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="text-align:center;"&gt;&amp;nbsp&amp;nbsp
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button"  id="103" value="Manual" onclick="Generar()"&gt;
&lt;input type="button"  value="Limpiar" onclick="limpia()"&gt;
&lt;/center&gt;
&lt;script&gt;
function limpia()
{
   document.getElementById("nom").value="";
   document.getElementById("pass").value="";
}
function copiar1() 
{
   let c=document.getElementById("nom"); 
   c.select();
   document.execCommand('copy');
}
function copiar2() 
{
   let c=document.getElementById("pass"); 
   c.select();
   document.execCommand('copy');
}
function Generar()
{
   let nom,serial,x,eax,ebx=0,edi=0,digi;
   
   nom = document.getElementById("nom").value;
   
   if(nom.length&gt;3)
   {
     ebx=1;
   
     for(x=0;x&lt;nom.length;x++)
	 {
	    digi=nom.substr(x,1).charCodeAt(0);
        eax = digi * ebx;
        edi = edi + eax;
        ebx = ebx + 6;
     }  
     serial = edi * 256;
     document.getElementById("pass").value = serial;
	}
   else
   {
      alert("El Nombre Tiene Que Ser Mayor De 3 Digitos");   
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>

<p></p><p>Solo copian y aguardan en el bloc de notas como "genera.html" y al ejecutarlo aparecerá lo siguiente:</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiQisjbz4gXe4LNO_Szk52_ERvBXn4vAM_4D4_aKAIm0rO57en8hvNAv-qlKev3s6gkuQClpfxsCcAnSxueCA-iqvPIzM9fwcr99Z0XNkxrUIL3erBKr0Gq1ty0xAZ5bSWX1TlgLBnceDdcnNAyjybVXOSFK8wPVB4Dg2jS3WS9FQjrKwVkJIKIGhHHo4Y/s817/Captura%20de%20pantalla%202026-03-02%20143729.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="184" data-original-width="817" height="144" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiQisjbz4gXe4LNO_Szk52_ERvBXn4vAM_4D4_aKAIm0rO57en8hvNAv-qlKev3s6gkuQClpfxsCcAnSxueCA-iqvPIzM9fwcr99Z0XNkxrUIL3erBKr0Gq1ty0xAZ5bSWX1TlgLBnceDdcnNAyjybVXOSFK8wPVB4Dg2jS3WS9FQjrKwVkJIKIGhHHo4Y/w640-h144/Captura%20de%20pantalla%202026-03-02%20143729.png" width="640" /></a></div><br /><p>Así que ahora lo probamos e ingresamos como serial flamer y nos da lo siguiente.</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivSYNAwVxNgQCoz4FYTcQVsmhJS2mbUSiNqTWiuUlJ2mrrxBpkHwg2V9wfUG9soMTmTFE5kppdsFhVCBMbJKv6ID-5E7uodb0kkiEnn2XzpD_awJ2SPG_zybfcUGmuMYuatUSO6vWbHB6Dpo3eWEJmprSAOmDQQCA-jlksqwThDy2d5xyTNrgSwXAbnI4/s926/Captura%20de%20pantalla%202026-03-02%20143910.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="207" data-original-width="926" height="144" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivSYNAwVxNgQCoz4FYTcQVsmhJS2mbUSiNqTWiuUlJ2mrrxBpkHwg2V9wfUG9soMTmTFE5kppdsFhVCBMbJKv6ID-5E7uodb0kkiEnn2XzpD_awJ2SPG_zybfcUGmuMYuatUSO6vWbHB6Dpo3eWEJmprSAOmDQQCA-jlksqwThDy2d5xyTNrgSwXAbnI4/w640-h144/Captura%20de%20pantalla%202026-03-02%20143910.png" width="640" /></a></div><br /><p>Después ingresamos los datos y nos arroja lo siguiente:</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxt4VDFokZCz2ESSuCkUSAus6laRZrCVpfZHL1pQFMDej8s5getey9Uai5fhLOe-ALKZ2fjGB8bU-kAzQ9NLj16oYcXHo-21l8XQf-PGDGC1fLkBOkQc4K8ChV23PHRURcutU3QBObLbzidPYyJhtTNB_-0wxBeYVrE4P0Ig6JP2tlp4JOe6YN3R3WEls/s378/Captura%20de%20pantalla%202026-03-02%20144030.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="330" data-original-width="378" height="279" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxt4VDFokZCz2ESSuCkUSAus6laRZrCVpfZHL1pQFMDej8s5getey9Uai5fhLOe-ALKZ2fjGB8bU-kAzQ9NLj16oYcXHo-21l8XQf-PGDGC1fLkBOkQc4K8ChV23PHRURcutU3QBObLbzidPYyJhtTNB_-0wxBeYVrE4P0Ig6JP2tlp4JOe6YN3R3WEls/s320/Captura%20de%20pantalla%202026-03-02%20144030.png" width="320" /></a></div><div><br /></div>Bueno espero les guste y viendo el código, se den una idea de cómo funciona el crackme.<div><br /></div><div>En fin saludos Flamer</div><div><br /></div>