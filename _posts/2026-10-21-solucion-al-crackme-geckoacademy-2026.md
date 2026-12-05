---
layout: post
title: "Solucion al Crackme GeckoAcademy 2026"
date: 2026-10-21
---

<p>Hola amigos hoy no puedo explicar el reto, ya que no tengo tiempo por mi trabajo, pero les dejo el generador de claves y el código del brute force del nivel 4 buenos este es el reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgYlNOz0L3WRm6judwP5QkasZ4gbSfzQc-CEXUXg4eer4n9Pdhsr45NIFgekU8_5UhKu1ruJV9q0sPfxuKDfJyVDDdG0h1xvBs9mP1JSrtBoxzRG13WzxmXSnj3zCKO3D8WJTjwXruZUcPW2_EaGjWwFiHY3pn2RT_zzEX9XFkTeH8DT0bizaB5RITZfbk/s846/Captura%20de%20pantalla%202026-10-18%20070548.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="533" data-original-width="846" height="202" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgYlNOz0L3WRm6judwP5QkasZ4gbSfzQc-CEXUXg4eer4n9Pdhsr45NIFgekU8_5UhKu1ruJV9q0sPfxuKDfJyVDDdG0h1xvBs9mP1JSrtBoxzRG13WzxmXSnj3zCKO3D8WJTjwXruZUcPW2_EaGjWwFiHY3pn2RT_zzEX9XFkTeH8DT0bizaB5RITZfbk/s320/Captura%20de%20pantalla%202026-10-18%20070548.png" width="320" /></a></div><p>Como podemos ver dice que tiene 4 niveles así que aquí les dejo el código del generador de claves en JavaScript y HTML para los primeros 3 niveles, otra cosa el nombre que usas en el primer nivel se usara en el tercero</p><p>



</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Reto GeckoAcademy 2026 ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Reto GeckoAcademy 2026   ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&lt;/label&gt;
&lt;input type="text" id="nom" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial Nivel 1:&lt;/label&gt;
&lt;input type="text" id="pass1" size='80' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial Nivel 2:&lt;/label&gt;
&lt;input type="text" id="pass2" size='80' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar3()"&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial Nivel 3:&lt;/label&gt;
&lt;input type="text" id="pass3" size='80' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar4()"&gt;&lt;br&gt;&lt;br&gt;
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
   let c=document.getElementById('pass1'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function copiar3() 
{
   let c=document.getElementById('pass2'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function copiar4() 
{
   let c=document.getElementById('pass3'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{ 
//===========AQUI EMPIEZA EL DEL NIVEL 1=======================================================================
   let nombre=document.getElementById("nom").value;
   alert("El Mismo Nombre Ingresado Se Usara En El Nivel 3 y Tiene Que Ser Igual o Mayor a 5 Digitos...");
   let x,digi,edx=0,suma=0,clave,eax,ebx;
   if(nombre.length&gt;4)
   {
      for(x=0;x&lt;nombre.length;x++)
      {
         digi=nombre[x].charCodeAt(0);
	 edx=edx+1;
	 eax=edx * digi;
	 suma+=eax;
      }
      suma=suma ^ 3221340382;
      suma = (suma &lt;&lt; 5) | (suma &gt;&gt;&gt; 27);
      clave=suma.toString(16);
      clave=clave.toUpperCase();
   
      while(clave.length&lt;8)
      {
         clave="0" + clave;
      }
      document.getElementById("pass1").value=clave;
//===========AQUI EMPIEZA EL DEL NIVEL 2=======================================================================
  
     let c1=calcula(4660,nombre),c2=calcula(43981,nombre),c3=calcula(30583,nombre);
     let c4= c1 ^ c2 ^ c3;
     let p1=c1.toString(16),p2=c2.toString(16),p3=c3.toString(16),p4=c4.toString(16);
   
     document.getElementById("pass2").value=p1.toUpperCase() + "-" + p2.toUpperCase() + "-" + p3.toUpperCase() + "-" + p4.toUpperCase();
//===========AQUI EMPIEZA EL DEL NIVEL 3=======================================================================  
    eax=5381;
    for(x=0;x&lt;nombre.length;x++)
    {
       edx=eax&lt;&lt;5;
       edx=edx+eax;
       digi=nombre[x].charCodeAt(0);
       eax=digi ^ edx; 
    }
    let aa=new Array(19,55,192,255,238,66,153,1);
    for(x=0;x&lt;aa.length;x++)
    {
       eax=eax ^ aa[x];
       if(eax&lt;0)
       {
          eax=4294967296 + eax;
       }
       eax =rol32(eax,7);
       eax=eax - 1640531527;
       ebx = eax &gt;&gt;&gt; 13;
       eax=eax ^ ebx;
       if(eax&lt;0)
       {
          eax=4294967296 + eax;
       }
    }
    ebx=eax;
    eax=eax ^ 3737181905;
   
    if(eax&lt;0)
    {
       eax=4294967296 + eax;
    }
   
    eax=rol32(eax,11);
    digi=eax.toString(16);
    while(digi.length&lt;8)
    {
       digi="0" + digi;
    }
    document.getElementById("pass3").value=ebx.toString(16).toUpperCase() + digi.toUpperCase();
  }
  else
  {
     alert("El Nombre Debe Ser Igual o Mayor a 5 Digitos...");
  }
}
//==================================================================================
function rol32(value, shift)
{
    let a=(value &lt;&lt; shift) | (value &gt;&gt;&gt; (32 - shift));
    if(a&lt;0)
    {
       a=4294967296 + a;
    }
    return a; 
}
//==================================================================================
function calcula(eax,nom)
{
   let digi,ebx,edx;
   for(x=0;x&lt;nom.length;x++)
    {
      digi=nom[x].charCodeAt(0);
      eax=digi ^ eax;
      eax=eax * 40503;
      eax=cortar(eax);
      ebx=eax &lt;&lt;3;
      edx=eax &gt;&gt; 13;
      eax=ebx | edx;
      eax=cortar(eax);
    }
	
    return eax;
}
//==================================================================================
function cortar(n)
{
   let d;
   d=n.toString(16);
   d=d.slice(-4);
   n=parseInt(d,16);
   
   return n;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>




<p></p><p>Aqui una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj1A4YtmMZn4g5gsMzNwGQ4e4AEydFGIUHpyo3ZcQrNr8adw5lI6OvTu3u7wL-7f0nRxDhwBVq11eJS2Fmm9tJAaMHMEdulSu_UDoxWf6RpF40uPxsak0fv6tWaa1Wgb6YzuBytcNVq8eNbuFeyZ_Ly8f1c04P-CfqrYNRF5VAXcUnwyY9C_xbuQPFoQqw/s971/Captura%20de%20pantalla%202026-10-18%20071202.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="288" data-original-width="971" height="119" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj1A4YtmMZn4g5gsMzNwGQ4e4AEydFGIUHpyo3ZcQrNr8adw5lI6OvTu3u7wL-7f0nRxDhwBVq11eJS2Fmm9tJAaMHMEdulSu_UDoxWf6RpF40uPxsak0fv6tWaa1Wgb6YzuBytcNVq8eNbuFeyZ_Ly8f1c04P-CfqrYNRF5VAXcUnwyY9C_xbuQPFoQqw/w400-h119/Captura%20de%20pantalla%202026-10-18%20071202.png" width="400" /></a></div><br /><p>Ahora para pasar el nivel 4 usaremos el siguiente código</p><p>
  
  
  
  
  
  </p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Brute Force Nivel 4 De Reto GeckoAcademy 2026&lt;/title&gt;
&lt;body&gt;
&lt;center&gt;
&lt;input type="button" value="Digito 1" onclick="brute(0)"&gt;
&lt;input type="button" value="Digito 2" onclick="brute(1)"&gt;
&lt;input type="button" value="Digito 3" onclick="brute(2)"&gt;
&lt;input type="button" value="Digito 4" onclick="brute(3)"&gt;
&lt;input type="button" value="Digito 5" onclick="brute(4)"&gt;
&lt;input type="button" value="Digito 6" onclick="brute(5)"&gt;
&lt;input type="button" value="Digito 7" onclick="brute(6)"&gt;
&lt;input type="button" value="Digito 8" onclick="brute(7)"&gt;
&lt;input type="button" value="Digito 9" onclick="brute(8)"&gt;
&lt;input type="button" value="Digito 10" onclick="brute(9)"&gt;
&lt;input type="button" value="Digito 11" onclick="brute(10)"&gt;
&lt;input type="button" value="Digito 12" onclick="brute(11)"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="text" id="nom" value="ZZZZZZZZZZZZ" maxlength=12&gt;&lt;br&gt;&lt;br&gt;
Resultado Del Serial Mas Cercano a 71EB175B&lt;br&gt;
&lt;input type="text" id="log" size="50" style="text-align:center;"&gt;&lt;br&gt;&lt;br&gt;
&lt;textarea id="res" rows="30" cols="50"&gt;&lt;/textarea&gt;
&lt;/center&gt;
&lt;script&gt;
function calcula(pass) //pass
{
   let suma =5381,xore=256;
   let largo=pass.length;
   let x,digi;
   
   for(x=0;x&lt;pass.length;x++)
   {
      suma = (suma &lt;&lt; 5) | (suma &gt;&gt;&gt; (32 - 5));
      if(suma&lt;0)
      {
	      suma=4294967296 + suma;
      }	   
      digi=pass[x].charCodeAt(0);
      suma=suma+digi;
      suma=suma ^ xore;
      if(suma&lt;0)
      {
	 suma=4294967296 + suma;
      }	
      xore++;
   }	
   suma=suma ^ 3405691582;
   if(suma&lt;0)
   {
      suma=4294967296 + suma;
   }	  
   if(suma.toString(16).toUpperCase()=="71EB175B")
   {
      alert("Son iguales...");
   }
   document.getElementById("log").value=pass + "-----&gt;" + suma.toString(16).toUpperCase();
   return suma;
}
function brute(p)
{
    const Symbols ="!#$%&amp;'()*+,-./0123456789:;&lt;=&gt;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~"; 
        
    let pass=document.getElementById("nom").value;
	let x,abajo=0,actual,arriba=4294967296,up="",down="";	
	for(x=0;x&lt;Symbols.length;x++)
	{
	    pass = pass.substring(0, p) + Symbols[x] + pass.substring(p + 1);
		actual=calcula(pass);
		if(actual==1911232347)
		{
		   break;
		}
		if(actual&lt;1911232347) //71EB175B
		{
		   if(actual&gt;abajo)
		   {
		      abajo=actual;
		      down=pass;
		   }
		}
		if(actual&gt;1911232347)
		{
		   if(actual&lt;arriba)
		   {
		      arriba=actual;
		     up=pass;
		   }
		}
	}
    document.getElementById("res").value="Por arriba---&gt;" + arriba.toString(16).toUpperCase() + "-----Serial: " + up + "\n\nPor abajo---&gt;" + abajo.toString(16).toUpperCase() + "-----Serial: " + down;		
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>

  
  
  
  
  
  
  
 <p></p><p>Aqui una foto</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZu9NBZ5TgDRrteYojtmFashsJDoGSQ8Y9WZF59_FrvmDmv-CbVM2T0vv_TsIwWpVBEljVu7udQQlfH4VJOjtCtEIYtRyuX3AsHiuT0yVV-x5J3s8hB7x4qN81nrE_GigiNCUvCClKy5v5gt2dzX-zPtnLgLseyzhbwdVFjBAW_lMXbkG6aMUL3hDQRYA/s832/Captura%20de%20pantalla%202026-10-18%20073725.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="568" data-original-width="832" height="218" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZu9NBZ5TgDRrteYojtmFashsJDoGSQ8Y9WZF59_FrvmDmv-CbVM2T0vv_TsIwWpVBEljVu7udQQlfH4VJOjtCtEIYtRyuX3AsHiuT0yVV-x5J3s8hB7x4qN81nrE_GigiNCUvCClKy5v5gt2dzX-zPtnLgLseyzhbwdVFjBAW_lMXbkG6aMUL3hDQRYA/s320/Captura%20de%20pantalla%202026-10-18%20073725.png" width="320" /></a></div><p><br /></p>Solo presionan el botón del dígito y en el campo de texto les aparecerá el serial que más se acerca por arriba y por debajo y después copean ese serial y lo ponen en el campo de texto serial y vuelven a presionar los botones de los dígitos yo encontré estos 2 seriales... Nota: hay más, pero yo me conforme con estos 2<p></p><p><span style="color: red;">Z(_ZZZ8ZZZtZ</span></p><p><span style="color: red;">VY6Co;YMYYYY</span></p><div>bueno saludos Flamer y espero les halla gustado</div><p><br /></p><p>=======================EDITO==========================</p>Bueno para no borrar lo de arriba les explicó un poco que hace el programa, creí que no iba a tener tiempo por eso hice lo de arriba bueno vamos por parte primero abrimos el reto con el x64dbg y buscamos las string y vemos que pide un nombre y un serial de 8 dígitos así que buscamos los string esos en el programa y vemos lo siguiente<div><br /><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhhlx5NB4kctqI-yXVe0fyrXpdAa64ozDL-_zEAc3g7blnCDrBkBgtuFujTccDSFBAI4lvkkpBtJ_fCiP9iTzC4bntVysZcjlFT_tCm9UMOe8sqaGry5XAZsop_mgOhmjcSzc3qUY7REZKzC9SV4gFpxGwaRejFRvVMjW9R7L_-nqkdtqGD9LPO57VIs98/s1218/Captura%20de%20pantalla%202026-10-19%20140239.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="255" data-original-width="1218" height="84" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhhlx5NB4kctqI-yXVe0fyrXpdAa64ozDL-_zEAc3g7blnCDrBkBgtuFujTccDSFBAI4lvkkpBtJ_fCiP9iTzC4bntVysZcjlFT_tCm9UMOe8sqaGry5XAZsop_mgOhmjcSzc3qUY7REZKzC9SV4gFpxGwaRejFRvVMjW9R7L_-nqkdtqGD9LPO57VIs98/w400-h84/Captura%20de%20pantalla%202026-10-19%20140239.png" width="400" /></a></div><br /><div>Así que damos clic en la línea seleccionada en la imagen y nos manda a esta zona, yo como nombre ingrese "polon" y como serial de 8 dígitos "33333333"</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyemvLw5a4sgOckbtM9LlFOg48xlK79wH7O0s6n1-Hc_sn4icilq1y4M2qNP4aAQ0TP1LELD3sNEjim7zsYjfKqQrIoegxMNqH51i_1UByR3hYrQaRu38YkWiAbiw-0ejFfMJMlOg69DeStUiFS1bsdQu0Y3BfiOhdeW1IxT76B5Hj4vPC1dw3P1r2Fnc/s1659/Captura%20de%20pantalla%202026-10-19%20140604.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="490" data-original-width="1659" height="119" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyemvLw5a4sgOckbtM9LlFOg48xlK79wH7O0s6n1-Hc_sn4icilq1y4M2qNP4aAQ0TP1LELD3sNEjim7zsYjfKqQrIoegxMNqH51i_1UByR3hYrQaRu38YkWiAbiw-0ejFfMJMlOg69DeStUiFS1bsdQu0Y3BfiOhdeW1IxT76B5Hj4vPC1dw3P1r2Fnc/w400-h119/Captura%20de%20pantalla%202026-10-19%20140604.png" width="400" /></a></div><br /><div>Así que revise los CALL de abajo y me encontré que donde se genera el serial está en el CALL que tiene el breakpoint y entramos en F7, pero aquí les dejo el código que es lo que hace</div><div><br /></div><div>
   
   
   
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF60BB11818 | 48:89C1                  | mov rcx,rax                                            |
00007FF60BB1181B | E8 10E20000              | call &lt;JMP.&amp;strlen&gt;                                     |
00007FF60BB11820 | 48:8945 E8               | mov qword ptr ss:[rbp-18],rax                          |
00007FF60BB11824 | 48:C745 F0 00000000      | mov qword ptr ss:[rbp-10],0                            |
00007FF60BB1182C | EB 23                    | jmp geckoacademy2026_7_challenge.7FF60BB11851          |
00007FF60BB1182E | 48:8B55 10               | mov rdx,qword ptr ss:[rbp+10]                          | [rbp+10]:"polon"
00007FF60BB11832 | 48:8B45 F0               | mov rax,qword ptr ss:[rbp-10]                          |
00007FF60BB11836 | 48:01D0                  | add rax,rdx                                            |
00007FF60BB11839 | 0FB600                   | movzx eax,byte ptr ds:[rax]                            |
00007FF60BB1183C | 0FB6C0                   | movzx eax,al                                           |
00007FF60BB1183F | 48:8B55 F0               | mov rdx,qword ptr ss:[rbp-10]                          |
00007FF60BB11843 | 83C2 01                  | add edx,1                                              |
00007FF60BB11846 | 0FAFC2                   | imul eax,edx                                           |
00007FF60BB11849 | 0145 FC                  | add dword ptr ss:[rbp-4],eax                           |
00007FF60BB1184C | 48:8345 F0 01            | add qword ptr ss:[rbp-10],1                            |
00007FF60BB11851 | 48:8B45 F0               | mov rax,qword ptr ss:[rbp-10]                          |
00007FF60BB11855 | 48:3B45 E8               | cmp rax,qword ptr ss:[rbp-18]                          |
00007FF60BB11859 | 72 D3                    | jb geckoacademy2026_7_challenge.7FF60BB1182E           |
00007FF60BB1185B | 8175 FC DEC001C0         | xor dword ptr ss:[rbp-4],C001C0DE                      |
00007FF60BB11862 | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF60BB11865 | BA 05000000              | mov edx,5                                              |
</code></pre></div>
   
   
   
   
   
   
   </div><div>&nbsp;<br /><div>Bueno me da peresa explicar linea por linea que es lo que hace asi que aqui les dejo el codigo en javascript</div><div><br /></div><div>
   
   
   
   
 <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">for(x=0;x&lt;nombre.length;x++)
{
   digi=nombre[x].charCodeAt(0);
   edx=edx+1;
   eax=edx * digi;
   suma+=eax;
}
suma=suma ^ 3221340382;
suma = (suma &lt;&lt; 5) | (suma &gt;&gt;&gt; 27);
</code></pre></div>
  
   
   
   </div><div><br /></div><div>como ven al salir del ciclo xorea por 3221340382 y luego en el CALL siguiente hace un rol con 5 el resultado que dio del xoreo&nbsp;</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif852CqvwsFbJWZtZ2YIQdwgU8F2G7rnSsNZHJXteT8x8v_BKJWdz0o87NmbPDTF_WWrqiYBzKEQ7BpEIvelpr-C0zE14xrhyrw-DZQRYcthTrT2Xh35KdMTVe9WmuYOQJl7WQ984vV61vvfpTPPBHM2WGmhE9IxbKjzIedqzS5Q2gL8DRn4qqVQSdLIk/s1610/Captura%20de%20pantalla%202026-10-19%20142205.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="716" data-original-width="1610" height="142" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif852CqvwsFbJWZtZ2YIQdwgU8F2G7rnSsNZHJXteT8x8v_BKJWdz0o87NmbPDTF_WWrqiYBzKEQ7BpEIvelpr-C0zE14xrhyrw-DZQRYcthTrT2Xh35KdMTVe9WmuYOQJl7WQ984vV61vvfpTPPBHM2WGmhE9IxbKjzIedqzS5Q2gL8DRn4qqVQSdLIk/s320/Captura%20de%20pantalla%202026-10-19%20142205.png" width="320" /></a></div><div><br /></div>por ultimo compara el resultado del rol con el serial de 8 digitos que ingresamos</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhX_X6shNytwAhlusTPf3O5LqUjJjV4x8rwFUyUaJgPHkiJWraMNqXX7bPebu9jAJ3Txy0jyN7bz5rG2po7RX_I1s7KT0Gi5VnUy_F-PgiMDQaYx23o5ZMrrfwmaT4lIsbocSzdHtSDz755Tt9HYrz-Ohdom0QvuRrDP0ujsZVvQ_50SXfzzNtFMx0I9Fk/s1332/Captura%20de%20pantalla%202026-10-19%20142528.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="695" data-original-width="1332" height="167" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhX_X6shNytwAhlusTPf3O5LqUjJjV4x8rwFUyUaJgPHkiJWraMNqXX7bPebu9jAJ3Txy0jyN7bz5rG2po7RX_I1s7KT0Gi5VnUy_F-PgiMDQaYx23o5ZMrrfwmaT4lIsbocSzdHtSDz755Tt9HYrz-Ohdom0QvuRrDP0ujsZVvQ_50SXfzzNtFMx0I9Fk/s320/Captura%20de%20pantalla%202026-10-19%20142528.png" width="320" /></a></div><br /><div><br /><div>Bueno ahora nos vamos al nivel 2 y vemos que nos pide un solo serial y está dividido en 4 partes</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhtXFb0JnMUNxtlWEANReLon6ZQI9jK53DLOjSNuY7LCiOWG4Z5uVeN9cAmob8BIt5oUscYeJlIoZFp2UhjTwBSMCTBl9MRFwV6QQ0J_Z_WbNhKwMG97g8asECwTaPpQAOwoBuc82TOUpCJ21Jmmb6EBnNlgyaxrl86vY88vvU7Cfn1iR3EpBsUKylvaTA/s875/Captura%20de%20pantalla%202026-10-19%20143410.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="435" data-original-width="875" height="159" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhtXFb0JnMUNxtlWEANReLon6ZQI9jK53DLOjSNuY7LCiOWG4Z5uVeN9cAmob8BIt5oUscYeJlIoZFp2UhjTwBSMCTBl9MRFwV6QQ0J_Z_WbNhKwMG97g8asECwTaPpQAOwoBuc82TOUpCJ21Jmmb6EBnNlgyaxrl86vY88vvU7Cfn1iR3EpBsUKylvaTA/s320/Captura%20de%20pantalla%202026-10-19%20143410.png" width="320" /></a></div><br /><div><br /></div><div>Así que nos vamos a los string y buscamos el mensaje incorrecto del segundo nivel este</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZ9YLJcqnIry-4qjEOZ1HH0m9qVM8EjDkc_Ykb0XHcRFrO5EJlNoHPDRuTWElLtn37HJ3aQVRbQ1P8JbRCkRxMi52kaXe4w0ZqMtBo-amtVubfwXu3nfnh5nw2FsUoN-aqX7HtkOkBzpAhZMtumnyam-SBPf5SGX9vyNx_1usC8rmgiUJZwpYXAlfKf_I/s1193/Captura%20de%20pantalla%202026-10-20%20113912.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="340" data-original-width="1193" height="114" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZ9YLJcqnIry-4qjEOZ1HH0m9qVM8EjDkc_Ykb0XHcRFrO5EJlNoHPDRuTWElLtn37HJ3aQVRbQ1P8JbRCkRxMi52kaXe4w0ZqMtBo-amtVubfwXu3nfnh5nw2FsUoN-aqX7HtkOkBzpAhZMtumnyam-SBPf5SGX9vyNx_1usC8rmgiUJZwpYXAlfKf_I/w400-h114/Captura%20de%20pantalla%202026-10-20%20113912.png" width="400" /></a></div><br /><div>Damos clic en el y nos manda a esta zona</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKv4suwYbr15XBOOvH_kVY4e3j2YbTWm6pILQipV6HoxGnyh_sCZ7qnGtiGPxqNzRgFGy01nYAWXexPPwINUL3iNiNFmGY5W9Sy8_0_3_8LQTNSFw_5oZyodn8zYvm6I2EjbI0QibofQ9EojGBEdu6c4tn5IvmhsFzKhcNo9jCoIo8qB6s74ccSR097J8/s1340/Captura%20de%20pantalla%202026-10-20%20114020.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="712" data-original-width="1340" height="213" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKv4suwYbr15XBOOvH_kVY4e3j2YbTWm6pILQipV6HoxGnyh_sCZ7qnGtiGPxqNzRgFGy01nYAWXexPPwINUL3iNiNFmGY5W9Sy8_0_3_8LQTNSFw_5oZyodn8zYvm6I2EjbI0QibofQ9EojGBEdu6c4tn5IvmhsFzKhcNo9jCoIo8qB6s74ccSR097J8/w400-h213/Captura%20de%20pantalla%202026-10-20%20114020.png" width="400" /></a></div><br /><div>Así que revisaremos el CALL que tiene el breakpoint, ya que podemos ver que está el menaje correcto y el incorrecto y entramos con F7 y vemos lo siguiente.</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVRg7TuvKjEkp5nOJwndf5qL5frXByVzlAupkkTAKXk7FGN7xi_xTdCKlio69gZ2LLKk4aVN4zMkR1pVpfQmfFK83aRHRSur9celW0290UCH68JXt4Qmht3Q-BgmimrdvOQwkQ_n1uAPdQIeFESfjKtwcnEx8hKUFZH8Bow-kVW_GHCEUDum4M0lG_wbw/s1698/Captura%20de%20pantalla%202026-10-20%20114439.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="664" data-original-width="1698" height="156" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVRg7TuvKjEkp5nOJwndf5qL5frXByVzlAupkkTAKXk7FGN7xi_xTdCKlio69gZ2LLKk4aVN4zMkR1pVpfQmfFK83aRHRSur9celW0290UCH68JXt4Qmht3Q-BgmimrdvOQwkQ_n1uAPdQIeFESfjKtwcnEx8hKUFZH8Bow-kVW_GHCEUDum4M0lG_wbw/w400-h156/Captura%20de%20pantalla%202026-10-20%20114439.png" width="400" /></a></div><br /><div>Como observan están 3 CALL que mandan llamar a la misma función e ingresan valores diferentes que son en hexadecimal el 1234, el ABCD y el 7777 mas el mismo nombre que ingresamos en el primer nivel... Por último al salir de esos CALL xorea los mismos valores obtenidos para obtener el 4 valor&nbsp; y despues los compara con el serial que ingresamos y si se preguntan que hacen esos CALL aquí les dejo el código en&nbsp; ASM y la versión en JavaScript</div><div><br /></div><div>
   
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF60B1719B1 | 55                       | push rbp                                               |
00007FF60B1719B2 | 48:89E5                  | mov rbp,rsp                                            |
00007FF60B1719B5 | 48:83EC 40               | sub rsp,40                                             |
00007FF60B1719B9 | 48:894D 10               | mov qword ptr ss:[rbp+10],rcx                          | [rbp+10]:"polon"
00007FF60B1719BD | 89D0                     | mov eax,edx                                            |
00007FF60B1719BF | 66:8945 18               | mov word ptr ss:[rbp+18],ax                            |
00007FF60B1719C3 | 0FB745 18                | movzx eax,word ptr ss:[rbp+18]                         |
00007FF60B1719C7 | 66:8945 FE               | mov word ptr ss:[rbp-2],ax                             |
00007FF60B1719CB | 48:8B45 10               | mov rax,qword ptr ss:[rbp+10]                          | [rbp+10]:"polon"
00007FF60B1719CF | 48:89C1                  | mov rcx,rax                                            |
00007FF60B1719D2 | E8 59E00000              | call &lt;JMP.&amp;strlen&gt;                                     |
00007FF60B1719D7 | 48:8945 E8               | mov qword ptr ss:[rbp-18],rax                          |
00007FF60B1719DB | 48:C745 F0 00000000      | mov qword ptr ss:[rbp-10],0                            |
00007FF60B1719E3 | EB 3B                    | jmp geckoacademy2026_7_challenge.7FF60B171A20          |
00007FF60B1719E5 | 48:8B55 10               | mov rdx,qword ptr ss:[rbp+10]                          | [rbp+10]:"polon"
00007FF60B1719E9 | 48:8B45 F0               | mov rax,qword ptr ss:[rbp-10]                          |
00007FF60B1719ED | 48:01D0                  | add rax,rdx                                            |
00007FF60B1719F0 | 0FB600                   | movzx eax,byte ptr ds:[rax]                            |
00007FF60B1719F3 | 0FB6C0                   | movzx eax,al                                           |
00007FF60B1719F6 | 66:3145 FE               | xor word ptr ss:[rbp-2],ax                             |
00007FF60B1719FA | 0FB745 FE                | movzx eax,word ptr ss:[rbp-2]                          |
00007FF60B1719FE | 66:69C0 379E             | imul ax,ax,9E37                                        |
00007FF60B171A03 | 66:8945 FE               | mov word ptr ss:[rbp-2],ax                             |
00007FF60B171A07 | 0FB745 FE                | movzx eax,word ptr ss:[rbp-2]                          |
00007FF60B171A0B | BA 03000000              | mov edx,3                                              |
00007FF60B171A10 | 89C1                     | mov ecx,eax                                            |
00007FF60B171A12 | E8 85FAFFFF              | call geckoacademy2026_7_challenge.7FF60B17149C         |
00007FF60B171A17 | 66:8945 FE               | mov word ptr ss:[rbp-2],ax                             |
00007FF60B171A1B | 48:8345 F0 01            | add qword ptr ss:[rbp-10],1                            |
00007FF60B171A20 | 48:8B45 F0               | mov rax,qword ptr ss:[rbp-10]                          |
00007FF60B171A24 | 48:3B45 E8               | cmp rax,qword ptr ss:[rbp-18]                          |
00007FF60B171A28 | 72 BB                    | jb geckoacademy2026_7_challenge.7FF60B1719E5           |
00007FF60B171A2A | 0FB745 FE                | movzx eax,word ptr ss:[rbp-2]                          |
00007FF60B171A2E | 48:83C4 40               | add rsp,40                                             |
00007FF60B171A32 | 5D                       | pop rbp                                                |
00007FF60B171A33 | C3                       | ret                                                    |
</code></pre></div>

   
   
   
   
   
   
   
   </div><div><br /></div><div><br /></div><div>Y el CALL que esta adentro de esta función, que es la que hace desplazamientos de bits</div><div><br /></div><div>
   
   
   
 <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF60B17149C | 55                       | push rbp                                               |
00007FF60B17149D | 48:89E5                  | mov rbp,rsp                                            |
00007FF60B1714A0 | 89C8                     | mov eax,ecx                                            |
00007FF60B1714A2 | 8955 18                  | mov dword ptr ss:[rbp+18],edx                          |
00007FF60B1714A5 | 66:8945 10               | mov word ptr ss:[rbp+10],ax                            |
00007FF60B1714A9 | 8365 18 0F               | and dword ptr ss:[rbp+18],F                            |
00007FF60B1714AD | 0FB755 10                | movzx edx,word ptr ss:[rbp+10]                         |
00007FF60B1714B1 | 8B45 18                  | mov eax,dword ptr ss:[rbp+18]                          |
00007FF60B1714B4 | 89C1                     | mov ecx,eax                                            |
00007FF60B1714B6 | D3E2                     | shl edx,cl                                             |
00007FF60B1714B8 | 89D0                     | mov eax,edx                                            |
00007FF60B1714BA | 41:89C0                  | mov r8d,eax                                            |
00007FF60B1714BD | 0FB755 10                | movzx edx,word ptr ss:[rbp+10]                         |
00007FF60B1714C1 | B8 10000000              | mov eax,10                                             |
00007FF60B1714C6 | 2B45 18                  | sub eax,dword ptr ss:[rbp+18]                          |
00007FF60B1714C9 | 89C1                     | mov ecx,eax                                            |
00007FF60B1714CB | D3FA                     | sar edx,cl                                             |
00007FF60B1714CD | 89D0                     | mov eax,edx                                            |
00007FF60B1714CF | 44:09C0                  | or eax,r8d                                             |
00007FF60B1714D2 | 5D                       | pop rbp                                                |
00007FF60B1714D3 | C3                       | ret                                                    |
</code></pre></div>
  
   
   
   
   
   
   
   
   
   </div><div><br /></div><div>Aquí su versión en JavaScript</div><div><br /></div><div>
   
   
   
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">let c1=calcula(4660,nombre),c2=calcula(43981,nombre),c3=calcula(30583,nombre);
let c4= c1 ^ c2 ^ c3;

function calcula(eax,nom)
{
   let digi,ebx,edx;
   for(x=0;x&lt;nom.length;x++)
    {
      digi=nom[x].charCodeAt(0);
      eax=digi ^ eax;
      eax=eax * 40503;
      eax=cortar(eax);
      ebx=eax &lt;&lt;3;
      edx=eax &gt;&gt; 13;
      eax=ebx | edx;
      eax=cortar(eax);
    }
	
    return eax;
}
</code></pre></div>

   
   
   
   
   
   </div><div><br /></div><div>Nota: perdonen por no explicar con más detalle, pero seme aria más largo el tutorial de por sí ya está largo, bueno seguimos el tercer nivel nos pide un nombre y un serial, donde el cual usaremos el mismo nombre del primer nivel mi generador de claves lo usa para no enredarnos mucho</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh1KYP9pg_QoAuqhFW3qhSGYJiKnRVAHzMU8W3nyF6-NqwwGZlIZhCVdW1-eJmiCTPcSYpMLlK71M-4fQh0REToEUXxg9VT_dw7XUUWAuyLo7Lml_Npb2xzxSagsu6f9mlkfmZdRssEo_IQ2BCVDfIjEpzG8QZEnj46V2Ipyz_nV0gBrwIHxi5acUgw_s4/s879/Captura%20de%20pantalla%202026-10-20%20120834.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="512" data-original-width="879" height="233" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh1KYP9pg_QoAuqhFW3qhSGYJiKnRVAHzMU8W3nyF6-NqwwGZlIZhCVdW1-eJmiCTPcSYpMLlK71M-4fQh0REToEUXxg9VT_dw7XUUWAuyLo7Lml_Npb2xzxSagsu6f9mlkfmZdRssEo_IQ2BCVDfIjEpzG8QZEnj46V2Ipyz_nV0gBrwIHxi5acUgw_s4/w400-h233/Captura%20de%20pantalla%202026-10-20%20120834.png" width="400" /></a></div><br /><div><br /></div><div>Para este nivel volvemos a irnos a las string y buscamos el mensaje incorrecto que es este</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiP60XUdOY0MpXC6KP2p_-ex2Hmpj7ip3q17I6e8cHd-YSKQnecqrytRLpPMeODCiMSPV115ls2gu-J4_LPqLkfYxwJo10lseb60ZzIikmxHaNgAm0n_Fzrur608HE_k67g_wQUZy4JOCWQFWsFySBfB8WHVPohQXoNtdro5fOR0K0p6DIcRgxwDy-S7fM/s1215/Captura%20de%20pantalla%202026-10-20%20135315.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="289" data-original-width="1215" height="95" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiP60XUdOY0MpXC6KP2p_-ex2Hmpj7ip3q17I6e8cHd-YSKQnecqrytRLpPMeODCiMSPV115ls2gu-J4_LPqLkfYxwJo10lseb60ZzIikmxHaNgAm0n_Fzrur608HE_k67g_wQUZy4JOCWQFWsFySBfB8WHVPohQXoNtdro5fOR0K0p6DIcRgxwDy-S7fM/w400-h95/Captura%20de%20pantalla%202026-10-20%20135315.png" width="400" /></a></div><br /><div>Y nos dirige a esta zona</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjSieUwJRQWwZizaE12RAx7bu11SwdeSDDa9oOV3iFB5BBJALNvci4ZPmaiKKMRH4ieJZAm1OF8pjrlsDlSyI02OAHlt-AXtzCMihCtWCbeei73E1n-5leKSeVWzPsSUqkrAyDjVQkyzfpA8p9rK0jwSWEW4eo1kyzGz95LEaeDtJWR8f-zJYUrCeKuAtg/s1569/Captura%20de%20pantalla%202026-10-20%20135516.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="729" data-original-width="1569" height="186" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjSieUwJRQWwZizaE12RAx7bu11SwdeSDDa9oOV3iFB5BBJALNvci4ZPmaiKKMRH4ieJZAm1OF8pjrlsDlSyI02OAHlt-AXtzCMihCtWCbeei73E1n-5leKSeVWzPsSUqkrAyDjVQkyzfpA8p9rK0jwSWEW4eo1kyzGz95LEaeDtJWR8f-zJYUrCeKuAtg/w400-h186/Captura%20de%20pantalla%202026-10-20%20135516.png" width="400" /></a></div><div><br /></div>Como podemos ver esta la API que compara y los mensajes correcto e incorrecto y por lógica el CALL que está arriba es el de la generación del serial, el que tiene el breakpoint así que entraremos a él con F7 para analizarlo y nos muestra esto</div><div><div><br /></div><div>
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF7B38A1F2B | 55                       | push rbp                                               |
00007FF7B38A1F2C | 48:89E5                  | mov rbp,rsp                                            |
00007FF7B38A1F2F | 48:83EC 40               | sub rsp,40                                             |
00007FF7B38A1F33 | 48:894D 10               | mov qword ptr ss:[rbp+10],rcx                          | [rbp+10]:__pioinfo
00007FF7B38A1F37 | 48:8955 18               | mov qword ptr ss:[rbp+18],rdx                          | [rbp+18]:"6565\n\n\n8\n\n1D2D-58DC\n\n"
00007FF7B38A1F3B | 4C:8945 20               | mov qword ptr ss:[rbp+20],r8                           |
00007FF7B38A1F3F | 48:8B45 10               | mov rax,qword ptr ss:[rbp+10]                          | [rbp+10]:__pioinfo
00007FF7B38A1F43 | 48:89C1                  | mov rcx,rax                                            |
00007FF7B38A1F46 | E8 54FFFFFF              | call geckoacademy2026_7_challenge.7FF7B38A1E9F         |
00007FF7B38A1F4B | 8945 FC                  | mov dword ptr ss:[rbp-4],eax                           |
00007FF7B38A1F4E | C745 F8 00000000         | mov dword ptr ss:[rbp-8],0                             |
00007FF7B38A1F55 | EB 24                    | jmp geckoacademy2026_7_challenge.7FF7B38A1F7B          |
00007FF7B38A1F57 | 8B45 F8                  | mov eax,dword ptr ss:[rbp-8]                           |
00007FF7B38A1F5A | 48:63D0                  | movsxd rdx,eax                                         |
00007FF7B38A1F5D | 48:8B45 18               | mov rax,qword ptr ss:[rbp+18]                          | [rbp+18]:"6565\n\n\n8\n\n1D2D-58DC\n\n"
00007FF7B38A1F61 | 48:01D0                  | add rax,rdx                                            |
00007FF7B38A1F64 | 0FB600                   | movzx eax,byte ptr ds:[rax]                            |
00007FF7B38A1F67 | 0FB6D0                   | movzx edx,al                                           |
00007FF7B38A1F6A | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF7B38A1F6D | 89C1                     | mov ecx,eax                                            |
00007FF7B38A1F6F | E8 75FFFFFF              | call geckoacademy2026_7_challenge.7FF7B38A1EE9         |
00007FF7B38A1F74 | 8945 FC                  | mov dword ptr ss:[rbp-4],eax                           |
00007FF7B38A1F77 | 8345 F8 01               | add dword ptr ss:[rbp-8],1                             |
00007FF7B38A1F7B | 837D F8 07               | cmp dword ptr ss:[rbp-8],7                             |
00007FF7B38A1F7F | 7E D6                    | jle geckoacademy2026_7_challenge.7FF7B38A1F57          |
00007FF7B38A1F81 | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF7B38A1F84 | 35 D1DEC0DE              | xor eax,DEC0DED1                                       |
00007FF7B38A1F89 | 8945 F4                  | mov dword ptr ss:[rbp-C],eax                           |
00007FF7B38A1F8C | 8B45 F4                  | mov eax,dword ptr ss:[rbp-C]                           |
00007FF7B38A1F8F | BA 0B000000              | mov edx,B                                              | 0B:'\v'
00007FF7B38A1F94 | 89C1                     | mov ecx,eax                                            |
00007FF7B38A1F96 | E8 E5F4FFFF              | call geckoacademy2026_7_challenge.7FF7B38A1480         |
00007FF7B38A1F9B | 8945 F4                  | mov dword ptr ss:[rbp-C],eax                           |
00007FF7B38A1F9E | 8B4D FC                  | mov ecx,dword ptr ss:[rbp-4]                           |
00007FF7B38A1FA1 | 48:8B45 20               | mov rax,qword ptr ss:[rbp+20]                          |
00007FF7B38A1FA5 | 8B55 F4                  | mov edx,dword ptr ss:[rbp-C]                           |
00007FF7B38A1FA8 | 895424 20                | mov dword ptr ss:[rsp+20],edx                          |
00007FF7B38A1FAC | 41:89C9                  | mov r9d,ecx                                            |
00007FF7B38A1FAF | 4C:8D05 22F20000         | lea r8,qword ptr ds:[7FF7B38B11D8]                     | 00007FF7B38B11D8:"%08X%08X"
00007FF7B38A1FB6 | BA 11000000              | mov edx,11                                             |
00007FF7B38A1FBB | 48:89C1                  | mov rcx,rax                                            |
00007FF7B38A1FBE | E8 1DDC0000              | call geckoacademy2026_7_challenge.7FF7B38AFBE0         |
00007FF7B38A1FC3 | 90                       | nop                                                    |
00007FF7B38A1FC4 | 48:83C4 40               | add rsp,40                                             |
00007FF7B38A1FC8 | 5D                       | pop rbp                                                |
00007FF7B38A1FC9 | C3                       | ret                                                    |
</code></pre></div>

   
   
   
   
   
   </div><div><br /></div><div><br /></div><div>Bueno solo se miran unos CALL y al último un xoreo de DEC0DED1, pero bueno aquí les muestro lo que tienen esos CALL el primero</div><div><br /></div><div>
   
   
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF7B38A1E9F | 55                       | push rbp                                               |
00007FF7B38A1EA0 | 48:89E5                  | mov rbp,rsp                                            |
00007FF7B38A1EA3 | 48:83EC 10               | sub rsp,10                                             |
00007FF7B38A1EA7 | 48:894D 10               | mov qword ptr ss:[rbp+10],rcx                          | [rbp+10]:__pioinfo
00007FF7B38A1EAB | C745 FC 05150000         | mov dword ptr ss:[rbp-4],1505                          |
00007FF7B38A1EB2 | EB 21                    | jmp geckoacademy2026_7_challenge.7FF7B38A1ED5          |
00007FF7B38A1EB4 | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF7B38A1EB7 | C1E0 05                  | shl eax,5                                              |
00007FF7B38A1EBA | 89C2                     | mov edx,eax                                            |
00007FF7B38A1EBC | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF7B38A1EBF | 01C2                     | add edx,eax                                            |
00007FF7B38A1EC1 | 48:8B45 10               | mov rax,qword ptr ss:[rbp+10]                          | [rbp+10]:__pioinfo
00007FF7B38A1EC5 | 0FB600                   | movzx eax,byte ptr ds:[rax]                            |
00007FF7B38A1EC8 | 0FB6C0                   | movzx eax,al                                           |
00007FF7B38A1ECB | 31D0                     | xor eax,edx                                            |
00007FF7B38A1ECD | 8945 FC                  | mov dword ptr ss:[rbp-4],eax                           |
00007FF7B38A1ED0 | 48:8345 10 01            | add qword ptr ss:[rbp+10],1                            | [rbp+10]:__pioinfo
00007FF7B38A1ED5 | 48:8B45 10               | mov rax,qword ptr ss:[rbp+10]                          | [rbp+10]:__pioinfo
00007FF7B38A1ED9 | 0FB600                   | movzx eax,byte ptr ds:[rax]                            |
00007FF7B38A1EDC | 84C0                     | test al,al                                             |
00007FF7B38A1EDE | 75 D4                    | jne geckoacademy2026_7_challenge.7FF7B38A1EB4          |
00007FF7B38A1EE0 | 8B45 FC                  | mov eax,dword ptr ss:[rbp-4]                           |
00007FF7B38A1EE3 | 48:83C4 10               | add rsp,10                                             |
00007FF7B38A1EE7 | 5D                       | pop rbp                                                |
00007FF7B38A1EE8 | C3                       | ret                                                    |
</code></pre></div>

   
   
   
   
   
   
   
   
   
   </div><div><br /></div><div><br /></div><div>El segundo y el CALL que está dentro de él</div><div><br /></div><div>
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF7B38A1EE9 | 55                       | push rbp                                               |
00007FF7B38A1EEA | 48:89E5                  | mov rbp,rsp                                            |
00007FF7B38A1EED | 48:83EC 20               | sub rsp,20                                             |
00007FF7B38A1EF1 | 894D 10                  | mov dword ptr ss:[rbp+10],ecx                          |
00007FF7B38A1EF4 | 89D0                     | mov eax,edx                                            |
00007FF7B38A1EF6 | 8845 18                  | mov byte ptr ss:[rbp+18],al                            |
00007FF7B38A1EF9 | 0FB645 18                | movzx eax,byte ptr ss:[rbp+18]                         |
00007FF7B38A1EFD | 3145 10                  | xor dword ptr ss:[rbp+10],eax                          |
00007FF7B38A1F00 | 8B45 10                  | mov eax,dword ptr ss:[rbp+10]                          |
00007FF7B38A1F03 | BA 07000000              | mov edx,7                                              |
00007FF7B38A1F08 | 89C1                     | mov ecx,eax                                            |
00007FF7B38A1F0A | E8 71F5FFFF              | call geckoacademy2026_7_challenge.7FF7B38A1480         |
00007FF7B38A1F0F | 8945 10                  | mov dword ptr ss:[rbp+10],eax                          |
00007FF7B38A1F12 | 816D 10 4786C861         | sub dword ptr ss:[rbp+10],61C88647                     |
00007FF7B38A1F19 | 8B45 10                  | mov eax,dword ptr ss:[rbp+10]                          |
00007FF7B38A1F1C | C1E8 0D                  | shr eax,D                                              |
00007FF7B38A1F1F | 3145 10                  | xor dword ptr ss:[rbp+10],eax                          |
00007FF7B38A1F22 | 8B45 10                  | mov eax,dword ptr ss:[rbp+10]                          |
00007FF7B38A1F25 | 48:83C4 20               | add rsp,20                                             |
00007FF7B38A1F29 | 5D                       | pop rbp                                                |
00007FF7B38A1F2A | C3                       | ret                                                    |
</code></pre></div>

   
   
   
   
   </div><div><br /></div><div>
   
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">00007FF7B38A1480 | 55                       | push rbp                                               |
00007FF7B38A1481 | 48:89E5                  | mov rbp,rsp                                            |
00007FF7B38A1484 | 894D 10                  | mov dword ptr ss:[rbp+10],ecx                          |
00007FF7B38A1487 | 8955 18                  | mov dword ptr ss:[rbp+18],edx                          |
00007FF7B38A148A | 8365 18 1F               | and dword ptr ss:[rbp+18],1F                           |
00007FF7B38A148E | 8B45 18                  | mov eax,dword ptr ss:[rbp+18]                          |
00007FF7B38A1491 | 8B55 10                  | mov edx,dword ptr ss:[rbp+10]                          |
00007FF7B38A1494 | 89C1                     | mov ecx,eax                                            |
00007FF7B38A1496 | D3C2                     | rol edx,cl                                             |
00007FF7B38A1498 | 89D0                     | mov eax,edx                                            |
00007FF7B38A149A | 5D                       | pop rbp                                                |
00007FF7B38A149B | C3                       | ret                                                    |
</code></pre></div>

   
   
   
   
   
   </div><div><br /></div><div>Y el tercer CALL es el mismo que esta adentro del segundo y lo que hace es un desplazamiento de bits hacia la izquierda con la instrucción rol, bueno creo que aquí les dejo su versión en JavaScript</div><div>
   
   
   
   
   <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">    eax=5381;
    for(x=0;x&lt;nombre.length;x++)
    {
       edx=eax&lt;&lt;5;
       edx=edx+eax;
       digi=nombre[x].charCodeAt(0);
	   eax=digi ^ edx; 
    }
    let aa=new Array(19,55,192,255,238,66,153,1);
    for(x=0;x&lt;aa.length;x++)
    {
       eax=eax ^ aa[x];
      if(eax&lt;0)
      {
         eax=4294967296 + eax;
      }
       eax =rol32(eax,7);
       eax=eax - 1640531527;
       ebx = eax &gt;&gt;&gt; 13;
       eax=eax ^ ebx;
      if(eax&lt;0)
      {
         eax=4294967296 + eax;
      }
    }
    ebx=eax;
    eax=eax ^ 3737181905;
   
    if(eax&lt;0)
    {
       eax=4294967296 + eax;
    }
   
    eax=rol32(eax,11);
    digi=eax.toString(16);
    while(digi.length&lt;8)
    {
       digi="0" + digi;
    }
    document.getElementById("pass3").value=ebx.toString(16).toUpperCase() + digi.toUpperCase();
  }
  else
  {
     alert("El Nombre Debe Ser Igual o Mayor a 5 Digitos...");
  }
</code></pre></div>

   
   
   
   
   
   
   
   </div><div><br /></div><div>Ahora para el último nivel solo les diré como encontrar la función encargada de validar el nivel, así que solo nos vamos a los string de nuevo y buscamos el mensaje correcto y también el incorrecto y es este</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8XQwsDuXRnnVTCC1RSC3gDO07Yel0kyP_BwLP6_6uoX36eTazY7DgGcAuiO_EoldKwT70tAF9fiTnPnHnkYJoswoQP0KwhZxbo-GeD4gm9U2N9INDRWt7AuN5xbvK3jg-ruaahUn6eFNPaaf4jutZu8Fi-FYa1kXlMXazwzBeF4dMa8H-dUGNnHtKyAs/s1434/Captura%20de%20pantalla%202026-10-20%20143315.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="251" data-original-width="1434" height="70" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8XQwsDuXRnnVTCC1RSC3gDO07Yel0kyP_BwLP6_6uoX36eTazY7DgGcAuiO_EoldKwT70tAF9fiTnPnHnkYJoswoQP0KwhZxbo-GeD4gm9U2N9INDRWt7AuN5xbvK3jg-ruaahUn6eFNPaaf4jutZu8Fi-FYa1kXlMXazwzBeF4dMa8H-dUGNnHtKyAs/w400-h70/Captura%20de%20pantalla%202026-10-20%20143315.png" width="400" /></a></div><br /><div>Después de eso solo damos doble clic en él y nos dirige a esta zona</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg_jmnRsBkIay3J4NdY1XMFZsu0K16N9HuyMPi4BstmNV_pio1YrAYgtxtBmRh4w6jKlxoHvz5OMXPIUj9zMDX6SIhW8sKXAGDX5-YZgol9UhrP_vxZ-xU4VhBrlbtYgd8sTx1hdj64Zp-UNke0hbdFrpOfBWFAhf3n86TN8zoWgKJppk4GOG9yyxdNlHQ/s1382/Captura%20de%20pantalla%202026-10-20%20143418.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="528" data-original-width="1382" height="122" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg_jmnRsBkIay3J4NdY1XMFZsu0K16N9HuyMPi4BstmNV_pio1YrAYgtxtBmRh4w6jKlxoHvz5OMXPIUj9zMDX6SIhW8sKXAGDX5-YZgol9UhrP_vxZ-xU4VhBrlbtYgd8sTx1hdj64Zp-UNke0hbdFrpOfBWFAhf3n86TN8zoWgKJppk4GOG9yyxdNlHQ/s320/Captura%20de%20pantalla%202026-10-20%20143418.png" width="320" /></a></div><br /><div>El CALL que tiene el breakpoint es el que genera o válida la clave para pasar el nivel 4, perdón por no entrar en detalles, pero se me hace muy largo explicar todo el proceso así que solo les deje la versión en JavaScript del fuerza bruta&nbsp;</div><div><br /></div><div>Bueno saludos Flamer y sé que me falto explicar mucho pero estresa tanto escribir y como decía PerterPunk es más fácil resolverlos que escribir un tutorial, a este le falto mucho, pero no quise entrar en detalles... Espero y me entiendan saludos</div><div><br /></div><div><br /></div><div>
   
   
   
   </div></div></div>