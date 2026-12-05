---
layout: post
title: "Solucion Al Crackme 1 De DobleCero"
date: 2026-07-12
---

<div><div>Hola amigos hoy veremos el crackme 1 de doblecero, este usuario es del año 2004 lo encontré en el foro y el crackme creo que también... Pero en fin el crackme es algo interesante y divertido algo bueno para quitarse el aburrimiento se puede parchar, pero lo bueno de esto es encontrar un serial válido y de paso hacer el keygen como decía mi amigo PeterPunk.</div><div><br /></div><div>Bueno pasamos a los hechos este reto solo acepta nombres con la cantidad de 1 a 6 dígitos si se pasa de 6 ya nos manda al cartelito incorrecto y la contraseña solo acepta de números menores a 8 dígitos.</div><div><br /></div><div>aquí una foto del reto</div></div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj_XmKhkHo-I6UlW0tvIeVnitEbQ-fhgP0K-syzzKfVBnn2w6tF1LA4H7pYmtCnSG4kHPtI1o8CFI_9F1WAzaYZY_8Zm34hau1qGrKkqejgF2P4gwskGlDfVayhZeuipqT6wY9D1VqWVZBUdcejpYw6ZNSibxwwZGCnmgd2XFsU7bhqZbbbabz7btyNQCU/s319/Captura%20de%20pantalla%202026-07-12%20134630.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="245" data-original-width="319" height="245" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj_XmKhkHo-I6UlW0tvIeVnitEbQ-fhgP0K-syzzKfVBnn2w6tF1LA4H7pYmtCnSG4kHPtI1o8CFI_9F1WAzaYZY_8Zm34hau1qGrKkqejgF2P4gwskGlDfVayhZeuipqT6wY9D1VqWVZBUdcejpYw6ZNSibxwwZGCnmgd2XFsU7bhqZbbbabz7btyNQCU/s1600/Captura%20de%20pantalla%202026-07-12%20134630.png" width="319" /></a></div><div><br /></div>Ahora ingresamos un nombre y un serial yo pondré como nombre "<span style="color: red;">polon</span>" y como contraseña "<span style="color: red;">123456</span>" y damos clic en registrar y nos lanza lo siguiente<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhac-XdpiVU8sXyKdhyphenhyphenEHsVoSfdqOIFMblLE6UTCiS52REt6j8jXpTPhzC3024gJyb6wxhjC7mgpRjtlt0k2xtHmaSf6gDSQXnBV8YTp_fzbc3P_uw3EpkagHKdJioXF9LhljIof4L_mzLZtuNj8L47sGk1jDU2vbhtbRaKJ8vU_S5Xgb2T37C3KHD0TN4/s461/Captura%20de%20pantalla%202026-07-12%20134842.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="461" data-original-width="369" height="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhac-XdpiVU8sXyKdhyphenhyphenEHsVoSfdqOIFMblLE6UTCiS52REt6j8jXpTPhzC3024gJyb6wxhjC7mgpRjtlt0k2xtHmaSf6gDSQXnBV8YTp_fzbc3P_uw3EpkagHKdJioXF9LhljIof4L_mzLZtuNj8L47sGk1jDU2vbhtbRaKJ8vU_S5Xgb2T37C3KHD0TN4/w320-h400/Captura%20de%20pantalla%202026-07-12%20134842.png" width="320" /></a></div><br /><div>Yo le hice un generador de claves y siempre me arroja la misma clave y con diferente nombre ya lo verán les dejaré el código aquí abajo, yo solo revertí las operaciones, el reto toma el primer dígito y el antepenúltimo del nombre ingresado y toma su valor ASCII y los concatena después hace una serie de operaciones las cuales verán en el código... como siempre se los dejaré en JavaScript y HTML</div><div><br /></div><div>


  
  
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 1 De DobleCero&lt;/title&gt;
&lt;style&gt;
.textbox
{
   background-color:black;
   color:lime;
   border-radius:8px;
   border:2px solid;
   height:30px;
   width:300px;
   text-align:center;
   font-size:15px;
}
.textbox:hover
{
   border-color: white;
}
.mark
{
   color:lime;
   font-size:35px;
}
.boton
{
   background-color:black;
   color:lime;
   border-radius:8px;
   border:2px solid;
   height:30px;
   width:100px;
}
.boton:hover
{
   border-color: white;
}
&lt;/style&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;marquee class="mark"&gt;Keygen Crackme 1 De DobleCero   ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;input type="button" value="Copiar" onclick="copiar1()" class="boton"&gt;
&lt;input type="text" id="nom" placeholder="Nombre" class="textbox"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Copiar" onclick="copiar2()" class="boton"&gt;
&lt;input type="text" id="pass" placeholder="Serial" class="textbox"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Generar" onclick="generar()" class="boton"&gt;
&lt;/center&gt; 
&lt;script&gt;
function copiar1() 
{
   let c=document.getElementById('nom'); 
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
   let nick=document.getElementById("nom").value.toUpperCase(); //toma el nombre ingresado y lo convierte en mayusculas
   let d1,d2,s1,s2,n,eax,ebx,ecx,edx;
   if(nick!="" &amp;&amp; nick.length&lt;7)
   {
      d1=nick[0];  //toma el primer digito
      d2=nick.substr(-3,1); //toma el antepenultimo digito
      s1=d1.charCodeAt(0); //convierte el digito a su valor ASCII
      s2=d2.charCodeAt(0); //convierte el digito a su valor ASCII
      n=parseInt(s1.toString() + s2.toString()); //los concatena y se almasena en n
	   
      eax=-200; //inicializa eax en -200
      ecx=0; //inicializa ecx en 0
      edx=0; //incializa edx en 0
      edi=0; //inicializa edi en 0
      ecx=ecx-eax; //ecx se le resta eax
      ecx=ecx+500; //a ecx sele suma 500
      eax=eax+400; //a eax sele suma 400
      ecx=ecx+1000; // se le suma 1000 a ecx
      eax=eax-500;  //a eax sele resta 500
      edx=edx-n;  //a edx se le resta n
      edi=edi-n;  // a edi se le resta n
      edi=edi-edx;  // a edi se le resta edx
      edi=edi+578;  //a edi se le suma 578
      edi=edi+ecx; // a edi se le suma ecx
      ecx=ecx-eax; //a ecx se le resta el valor de eax 
      ecx=ecx+60; //a ecx se le suma 60
      eax=eax+1900; //a eax se le suma 1900
      edx=edx-25698; // edx se le resta 25698
      edi=edi ^ 7; // edi es xoreado con 7
      edi=eax; // edi valdra lo mismo que eax
      ebx=ebx ^ 3; // xorea ebx con 3
      ebx=eax; // ebx valdra lo mismo que eax
      ecx=ecx-170; // ecx sele resta 170
      eax=eax-214; // eax sele resta 214
	    
      document.getElementById("pass").value=ecx.toString() + eax.toString();
   }
   else
   {
      alert("Error Hay Campos Vacios o El Nombre Tiene Mas De 6 Digitos...");
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>








</div><div><br /><div>Si lo quieren probar solo copean y pegan en el bloc de notas como "<span style="color: red;">generador.html</span>" y lo ejecutan aquí una foto del keygen</div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfYm86r2w7gwEGhzHYWZZyf0y2IR0jp6AM0oSyil9tha4c4cCW6bSdC33d5uVCCOZO8lzOFKkMJH4AiBr46bS61qKDqy8Nu0E0UAvIDnZ3Yc7qv4BSGJepBGhkVyfPd2SuhQSM1rcInZEmq3VmTCR684_m2f9YAMWOEqch-9j_Hk-V4xjRmSQwgp_UtrI/s786/Captura%20de%20pantalla%202026-07-12%20141615.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="244" data-original-width="786" height="124" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfYm86r2w7gwEGhzHYWZZyf0y2IR0jp6AM0oSyil9tha4c4cCW6bSdC33d5uVCCOZO8lzOFKkMJH4AiBr46bS61qKDqy8Nu0E0UAvIDnZ3Yc7qv4BSGJepBGhkVyfPd2SuhQSM1rcInZEmq3VmTCR684_m2f9YAMWOEqch-9j_Hk-V4xjRmSQwgp_UtrI/w400-h124/Captura%20de%20pantalla%202026-07-12%20141615.png" width="400" /></a></div><br />Bueno ya tenemos la clave para el nombre "<span style="color: red;">polon</span>" ahora buscamos el reto e ingresamos el nombre "<span style="color: red;">polon</span>" y la clave "<span style="color: red;">18901386</span>" y nos arroja lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeL4N_ngaadjwUVxAGnujeffZgBDzfftAlVRBoLtGkpdDS_hWnHeInSe9Pd_DG2ylN6TPBWPiF7WjsrEzzLZHg4D0dpddEDoFcEWcRPN7SOkjXhpa9Ohm4df_1xQG60wePkaYF2mId5pZ0-LwYnrpoa8_6kkkHPA6nrHAPfAlvxwX-3DOfJ5-oE0x5ULk/s480/Captura%20de%20pantalla%202026-07-12%20141832.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="480" data-original-width="356" height="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeL4N_ngaadjwUVxAGnujeffZgBDzfftAlVRBoLtGkpdDS_hWnHeInSe9Pd_DG2ylN6TPBWPiF7WjsrEzzLZHg4D0dpddEDoFcEWcRPN7SOkjXhpa9Ohm4df_1xQG60wePkaYF2mId5pZ0-LwYnrpoa8_6kkkHPA6nrHAPfAlvxwX-3DOfJ5-oE0x5ULk/w296-h400/Captura%20de%20pantalla%202026-07-12%20141832.png" width="296" /></a></div><br /><div>Si buscan el crackme lo encontraran en el foro el hacker.net...Bueno creo que eso es todo saludos Flamer&nbsp;</div><div><br /></div><div><br /></div></div>