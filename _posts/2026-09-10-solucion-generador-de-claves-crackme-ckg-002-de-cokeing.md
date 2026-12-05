---
layout: post
title: "Solucion Generador De Claves Crackme CKG_002 de Cokeing"
date: 2026-09-10
---

<div>Hola amigos hoy les traigo el generador de claves del crackme del usuario Cokeing es algo sencillo de resolver, pero así es como aprende uno con lo básico aquí una foto del reto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhECFUr3LfaSAtyPamoYQi_ZEgfFb_6F8q2rKevZ_5oPutA5KdKzousEWWvLdVVFtX03kG0N79eWj_5V6XR_2Won4UGCA36CbOQFrrXPK4oWP_1EOi0htxStR9tl4-jBoJIIHOT2jQk08ASOEHOXYYZuQTlZ22UAMZQnP907Qq1wc4d2giZWhieaVycHxo/s795/Captura%20de%20pantalla%202026-09-10%20133435.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="539" data-original-width="795" height="271" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhECFUr3LfaSAtyPamoYQi_ZEgfFb_6F8q2rKevZ_5oPutA5KdKzousEWWvLdVVFtX03kG0N79eWj_5V6XR_2Won4UGCA36CbOQFrrXPK4oWP_1EOi0htxStR9tl4-jBoJIIHOT2jQk08ASOEHOXYYZuQTlZ22UAMZQnP907Qq1wc4d2giZWhieaVycHxo/w400-h271/Captura%20de%20pantalla%202026-09-10%20133435.png" width="400" /></a></div><br /><div>Como vemos pide 2 datos nick y nick transformado, bueno ahora lo abrimos con el x32dbg y primeramente vemos los string o cadenas de texto y nos muestra esto, así que damos doble clic en él</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEikWKF20Sumugz4rLfrjq-AWE6d0mWWkcjkA_EWXrJqqzYGGb4tgvZvWO6WcRMgwbOH7eebtFEdAv8EbBQERGk1wdmY4p5DQAYtZ0lKAvJP8-nN9l6RxYggWhKJgueGR6WSP414dwB_sPEswYtaUTT1Z35kMUu1mGnS1Jy6wC3Luv7xz9M9mqF2E3Z7KDE/s977/Captura%20de%20pantalla%202026-09-10%20133709.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="268" data-original-width="977" height="110" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEikWKF20Sumugz4rLfrjq-AWE6d0mWWkcjkA_EWXrJqqzYGGb4tgvZvWO6WcRMgwbOH7eebtFEdAv8EbBQERGk1wdmY4p5DQAYtZ0lKAvJP8-nN9l6RxYggWhKJgueGR6WSP414dwB_sPEswYtaUTT1Z35kMUu1mGnS1Jy6wC3Luv7xz9M9mqF2E3Z7KDE/w400-h110/Captura%20de%20pantalla%202026-09-10%20133709.png" width="400" /></a></div><br /><div>Y continuación nos muestra esto, como ven dimos en el blanco</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTdgWCXY-YqisPWIV-E2G1dFIK38ztULl5s4mnQTNCYLGxd1QVo6Ud_GQ_Iz3Vj2t4YlEjEBLngNVacR5Ch4bI94kb8Kc7eABVw_61j6cHzBjBQ8CNoa4kFUKEw8mUqJr45i2KE2hBYB_7_K-kKuBcLyXtTLoHf9g2zGRNf6tf5dti2vjyEmAkWtSXShY/s1293/Captura%20de%20pantalla%202026-09-10%20133839.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="724" data-original-width="1293" height="224" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTdgWCXY-YqisPWIV-E2G1dFIK38ztULl5s4mnQTNCYLGxd1QVo6Ud_GQ_Iz3Vj2t4YlEjEBLngNVacR5Ch4bI94kb8Kc7eABVw_61j6cHzBjBQ8CNoa4kFUKEw8mUqJr45i2KE2hBYB_7_K-kKuBcLyXtTLoHf9g2zGRNf6tf5dti2vjyEmAkWtSXShY/w400-h224/Captura%20de%20pantalla%202026-09-10%20133839.png" width="400" /></a></div><br /><div><br /></div><div>Así que ponemos un breakpoint en la línea 00401374 y pondré como nick "polon" y en el siguiente campo "123456"</div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjFVszgccNyYeNxxVndrtIJQjaH4kzrXVaEhnwhOj3yAwwvb_6wovfj-KZgFolQwy6TL2OziKstcNy1Ahid_BybP_W2rdqaa995KWqp5NtOmt_kZRRtBntOMaX7Eq66BDbdau0-JL0j10nTs-SZ923evYHTm0VHiwwyfb83S5kIz9newXqlO38Ai3k2H18/s1734/Captura%20de%20pantalla%202026-09-10%20134704.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="716" data-original-width="1734" height="165" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjFVszgccNyYeNxxVndrtIJQjaH4kzrXVaEhnwhOj3yAwwvb_6wovfj-KZgFolQwy6TL2OziKstcNy1Ahid_BybP_W2rdqaa995KWqp5NtOmt_kZRRtBntOMaX7Eq66BDbdau0-JL0j10nTs-SZ923evYHTm0VHiwwyfb83S5kIz9newXqlO38Ai3k2H18/w400-h165/Captura%20de%20pantalla%202026-09-10%20134704.png" width="400" /></a></div><br /><div>Como vemos convirtió el nick a mayúsculas y toma dígito por dígito del nick y le suma el valor de F que en decimal es 15...así que me fui hasta la línea 004013C9 y mire con que valor compara y mire lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiI4T36IFiV_bB8Fd7vZP9seJXY0s7nVnT0UzhmS5NdcNJGE9DQHdZhFh9bJzRHsTwVXkNDgS76sWKilXacLmgbBAj4c6QNrdHh7LBKFI5WYsDVPkI827M3EAnDaIPzCTCCO9l1_TBvpGUmCendLLiFM5pUpXEZGMtX2rbQSOddB3SS-MXtrW9a_8EbIds/s1663/Captura%20de%20pantalla%202026-09-10%20135420.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="510" data-original-width="1663" height="122" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiI4T36IFiV_bB8Fd7vZP9seJXY0s7nVnT0UzhmS5NdcNJGE9DQHdZhFh9bJzRHsTwVXkNDgS76sWKilXacLmgbBAj4c6QNrdHh7LBKFI5WYsDVPkI827M3EAnDaIPzCTCCO9l1_TBvpGUmCendLLiFM5pUpXEZGMtX2rbQSOddB3SS-MXtrW9a_8EbIds/w400-h122/Captura%20de%20pantalla%202026-09-10%20135420.png" width="400" /></a></div><br /><div>Bueno ahora ya saben como se genera el serial así que les dejaré un generador de claves en HTML y JavaScript... Otra cosa como máximo el crackme solo acepta nick de 14 dígitos, aquí el código</div><div>
  
  
  
  
  
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme CKG_002 de Cokeing  ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Generador De Claves Crackme CKG_002 de Cokeing ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&lt;/label&gt;
&lt;input type="text" id="nom" size='75' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='90' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;

&lt;input type="button"  value="Generar" onclick="manual()" id="boton1"&gt;
&lt;input type="button"  value="Automatico" onclick="auto()" id="boton2"&gt;
&lt;input type="button"  value="Limpiar" onclick="limpia()" id="boton3"&gt;
&lt;/center&gt;
&lt;script&gt;
let tiempo;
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
function limpia()
{
   document.getElementById("nom").value="";
   document.getElementById("pass").value="";
}
//==================================================================================
function corre()
{
   let cadena="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
   let largo=parseInt(Math.random() * (14 - 1) + 1);
   let x,posi,nick="";
   
   for(x=0;x&lt;largo;x++)
   {
      posi=parseInt(Math.random() * ((cadena.length-1) - 0) + 0);
      nick+=cadena[posi];
	  
   }
   document.getElementById("nom").value=nick;
   document.getElementById("pass").value=genera(nick); 
   
   tiempo=setTimeout("corre()",10);
}
//==================================================================================
function auto()
{
   if(document.getElementById("boton2").value=="Automatico")
   {
      document.getElementById("boton2").value="Detener";
      document.getElementById("boton1").disabled = true;
      document.getElementById("boton3").disabled = true;
      corre();
   }
   else 
   {
      document.getElementById("boton2").value="Automatico";
      document.getElementById("boton1").disabled = false;
      document.getElementById("boton3").disabled = false;
      clearTimeout(tiempo);
   }
}
//==================================================================================
function genera(nombre)
{
   let x,digi,clave="";
   nombre=nombre.toUpperCase();
   for(x=0;x&lt;nombre.length;x++)
   {
      digi=nombre[x].charCodeAt(0);
      digi=digi + 15;
      clave+=String.fromCharCode(digi);
   }
   
   return clave;
}
//==================================================================================
function manual()
{
   let nom=document.getElementById("nom").value;
   if(nom.length&gt;0 &amp;&amp; nom.length&lt;=14)
   {
      document.getElementById("pass").value=genera(nom);
   }
   else
   {
      alert("Error El Campo Nombre Esta Vasio o Superastes El Limite...");
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>
  
  
  
  
  
  
  
  
  
  
  </div><div><br /></div><div>Así que lo probé y me muestra esto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjF0lOTxNK12P0-ih5lNMYZ0fdaaCkKgf2OstYxhyI1-PridRr-zrGjRwEQ1eP4WSnLFa4Z5oa7CP8OKKdA29ZPKQPdgubFpyOOWoltq3IpHsRapdiG4AaOXVqgQ5TO1se3V8SYHW-TSMJmCGIoxgr8vFS9Vpi8cp1HRlykHchSvCfgvgm-wATJu8lNbo4/s1290/Captura%20de%20pantalla%202026-09-10%20140110.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="477" data-original-width="1290" height="148" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjF0lOTxNK12P0-ih5lNMYZ0fdaaCkKgf2OstYxhyI1-PridRr-zrGjRwEQ1eP4WSnLFa4Z5oa7CP8OKKdA29ZPKQPdgubFpyOOWoltq3IpHsRapdiG4AaOXVqgQ5TO1se3V8SYHW-TSMJmCGIoxgr8vFS9Vpi8cp1HRlykHchSvCfgvgm-wATJu8lNbo4/w400-h148/Captura%20de%20pantalla%202026-09-10%20140110.png" width="400" /></a></div><br /><div>Bueno espero les haya gustados saludos Flamer</div><div><br /></div>