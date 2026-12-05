---
layout: post
title: "Generador De Claves Del Reto #3 de Rogerfm.Net"
date: 2025-08-24
---

<p>Hola amigos hoy les dejo el codigo del generador de claves del reto numero #3 de la pagina Rogerfm en javascript y html...se los dejo para que lo analicen y vean como el reto genera la clave aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiiZoOg2y0ewcW5QH50rBTA_M5ANo3mpMKJL2nG0zI2pymNkpXe0c-VRh8atR7QPeJ-6dPPah_eiKcGF26vnbiKJB0ZgyWgjvMI_41CipUQ8KnlbhORxfwplZPEb8WOIW_OVNLVayqpHRwNsb-wsDjsURFgR2A8XQMni-3uhAMrW4e0Jk3T_LVN94kQBuM/s331/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="180" data-original-width="331" height="174" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiiZoOg2y0ewcW5QH50rBTA_M5ANo3mpMKJL2nG0zI2pymNkpXe0c-VRh8atR7QPeJ-6dPPah_eiKcGF26vnbiKJB0ZgyWgjvMI_41CipUQ8KnlbhORxfwplZPEb8WOIW_OVNLVayqpHRwNsb-wsDjsURFgR2A8XQMni-3uhAMrW4e0Jk3T_LVN94kQBuM/s320/1.png" width="320" /></a></div><div><br /></div>En el campo name solo se aceptan de 4 digitos en adelante pero eso lo explica el generador de claves aqui una foto de el<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhD-AbXHrIAg-ha8VmBGUSWerxD5XSuZ_AXe4Rw9UN0gJmBo4NAshHe1DUknJ1j0oKyGiOvthN0JgemcqSaNVYGqwUhL0KtmsPPE6Bw-qm8lSSmszr_Amo4FlXQKgGHG1bzCbPcjMlOc2ZNA9TRfjx1llb8TZEroE3zx-CxZZxFonR7zLK1VrOzhbIjeTU/s693/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="217" data-original-width="693" height="200" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhD-AbXHrIAg-ha8VmBGUSWerxD5XSuZ_AXe4Rw9UN0gJmBo4NAshHe1DUknJ1j0oKyGiOvthN0JgemcqSaNVYGqwUhL0KtmsPPE6Bw-qm8lSSmszr_Amo4FlXQKgGHG1bzCbPcjMlOc2ZNA9TRfjx1llb8TZEroE3zx-CxZZxFonR7zLK1VrOzhbIjeTU/w640-h200/1.png" width="640" /></a></div><br /><div>ahora el codigo del generador de claves</div><div><br /></div><div>
  
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme #3 De Rogerfm.Net ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Crackme #3 de Rogerfm.Net&lt;/h1&gt;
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
 let x=0,digi="",edx=0,clave=0,r=17;
 
 if(nom.length&gt;=4)
   { 
     for(x=0;x&lt;nom.length;x++)
     {
        digi=nom.substr(x,1);
   	    edx=digi.charCodeAt()+2159;
	    clave+=(edx * r);
	    r++; 
     }
  
	 document.getElementById("pass").value=clave.toString(); 
   }	 
   else
   {
       alert("El nombre debe ser mayor o igual a 4 digitos");
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  
  
<br /><p>bueno solo lo copean lo pegan en el bloc de notas y lo aguardan con cualquier nombre pero con la extencion .html</p><p>aqui una foto de la clave Flamer</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjCyH5YbdKJdhda-pn61yBi7Vsy71fo50b5y6GTH1d6XgAeKCOy4acWKDLha2HS31HxczDvBBbWBkZlARygHonHFVAiEX3LO_wXY2GcqRXf8K3ymZL1afzMG0wL1Nd8s0S20hLccZ82smPN-0Bj_tLJo2bNc6V_sBgcXnnA3L_g2gPjkgm8dbTkQ_Gw5C0/s589/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="196" data-original-width="589" height="212" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjCyH5YbdKJdhda-pn61yBi7Vsy71fo50b5y6GTH1d6XgAeKCOy4acWKDLha2HS31HxczDvBBbWBkZlARygHonHFVAiEX3LO_wXY2GcqRXf8K3ymZL1afzMG0wL1Nd8s0S20hLccZ82smPN-0Bj_tLJo2bNc6V_sBgcXnnA3L_g2gPjkgm8dbTkQ_Gw5C0/w640-h212/1.png" width="640" /></a></div>ahora la ponemos en el reto y veamos lo que nos arroja</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEginj12zmNttNMs-1d4gWeujaR65HuCplI4ra9w9otiS30zp0O9Ax-VO1wJ5uL9cdH2Us1Pmx1tReau63_nqTY5PrGB0CIUUMx6AI5fobWKjpnIeF0QKhefM5sYnFAZx6Ow3Ouw6AmTdoBSq778uIx-PxdM41-OSvMJWyBVzefVSRAK_gIqAbT30E6g9kA/s421/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="322" data-original-width="421" height="306" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEginj12zmNttNMs-1d4gWeujaR65HuCplI4ra9w9otiS30zp0O9Ax-VO1wJ5uL9cdH2Us1Pmx1tReau63_nqTY5PrGB0CIUUMx6AI5fobWKjpnIeF0QKhefM5sYnFAZx6Ow3Ouw6AmTdoBSq778uIx-PxdM41-OSvMJWyBVzefVSRAK_gIqAbT30E6g9kA/w400-h306/1.png" width="400" /></a></div><br /><div>bueno mirando el codigo veran como se genera la clave solo toma cada digito del nombre toma su valor ascii y le suma 2159 para despues dicho resultado es multiplicarlo por r, r es inicializado en 17 y en cada digito que va obteniendo va aumentando...por decir asi en el primer digito r sera igual a 17 en el segundo 18 en el tercero 19 y asi&nbsp;sucesivamente y dicho resultado es sumado con el resultado anterior en la variable clave</div><div><br /></div><div>bueno espero les guste saludos Flamer<p><br /></p></div>