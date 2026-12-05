---
layout: post
title: "Generador De Claves Del Reto jfkener"
date: 2025-09-05
---

<p>Hola amigos hoy les dejare el generador de claves del reto ya mensionado en el titulo la verda no se el nombre o nick del creador del reto solo se su correo por que lo dejo en el reto este es</p><p>jfkener@hotmail.com</p><p>tampoco me acuerdo de donde los descargue ya busque en el foro del hacker.net y no...bueno en fin aqui una foto del reto</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhoAKR-iIBcvIY94RXOARBMSp3XWduIQ30oq0p_qGxrwz5OumohP1F0YKHsMV3wKQiaIaseyt0JcbnQ4Qt0eVdL3yjZ0E6XSRw037TORTHa3P_jI-WQeP6lRPOtC4p7_LOQRlqwsYjGxzdV2H59a_j1-4wouP7T4BtcZoDguDrdK6H5k_EFQeKO8XLy5r4/s481/sintitulo.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="321" data-original-width="481" height="268" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhoAKR-iIBcvIY94RXOARBMSp3XWduIQ30oq0p_qGxrwz5OumohP1F0YKHsMV3wKQiaIaseyt0JcbnQ4Qt0eVdL3yjZ0E6XSRw037TORTHa3P_jI-WQeP6lRPOtC4p7_LOQRlqwsYjGxzdV2H59a_j1-4wouP7T4BtcZoDguDrdK6H5k_EFQeKO8XLy5r4/w400-h268/sintitulo.png" width="400" /></a></div><p><br /></p>si alguien lo conose me dice para cambiar el titulo...bueno como lo comenta hay que activar el boton asi que aqui les dejo una foto del editor hexadecimal para los bits que vamos a cambiar...la primera es el crack<p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgj8b3Jv1VZNgWXw_tHrjveDjQlNDP3KJpSRyqrme6JAbjecgRsmEWvHFBKMFO7-zTXmJM30CBdPsgCWljQjKzQ1UoomivOmhl1f_oOpP4flVHUBmNN4KVQDc5gyd-K8TeOuf25A4IsCCQ5M8c3nESlnL1I-EGGsE23u7-qSHSDtyiEzJbSjbrnZ0emTmI/s622/sintitulo.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="314" data-original-width="622" height="324" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgj8b3Jv1VZNgWXw_tHrjveDjQlNDP3KJpSRyqrme6JAbjecgRsmEWvHFBKMFO7-zTXmJM30CBdPsgCWljQjKzQ1UoomivOmhl1f_oOpP4flVHUBmNN4KVQDc5gyd-K8TeOuf25A4IsCCQ5M8c3nESlnL1I-EGGsE23u7-qSHSDtyiEzJbSjbrnZ0emTmI/w640-h324/sintitulo.png" width="640" /></a></div><div><br /></div>este es el original<div><br /><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1YyPJJhsn-5aYwfoRWaQjy7YgbYZhvilsKMnrIqrua4Ej-0dJ9GRTcHAaCo_VslyZKW-IMvGvTgiITjy5zGjMVEPG-n5rjgc0pdDXQTl3QdZCvx3MOsrZjLLN9krA4-qj_YkPuxsjqihV9zp81iM1iqhi2Hb4ELkJUUmEPRw4DqT394T0U7X38GBqT2s/s649/2.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="314" data-original-width="649" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1YyPJJhsn-5aYwfoRWaQjy7YgbYZhvilsKMnrIqrua4Ej-0dJ9GRTcHAaCo_VslyZKW-IMvGvTgiITjy5zGjMVEPG-n5rjgc0pdDXQTl3QdZCvx3MOsrZjLLN9krA4-qj_YkPuxsjqihV9zp81iM1iqhi2Hb4ELkJUUmEPRw4DqT394T0U7X38GBqT2s/s16000/2.png" /></a></div><br /><div>asi que les dare una breve&nbsp;explicacion de como genera la clave, primero toma el nombre lo voltea, cuando digo que lo voltea me refiero aque si ingresamos como nombre "polo" al voltearlo quedaria asi</div><div>"olop" despues toma el primer digito lo convierte en su valor ascii y le suma la longitud del nombre en este caso polo tiene una longitud de 4 digitos y despues de sumarlo lo convierte asu valor ascii y si es el primer digito lo convierte en mayusculas el segundo no, el tercero si y el cuarto no y asi sucesivamente</div><div><br /></div><div>despues de terminar agrega un guion "-" y vuelve a tomar el primer digito y en ves de sumarle la longitud del campo nombre le suma 3 y para despues convertirlo a su valor ascii y hacer lo mismo si es el primero convertirlo a mayusculas, si es el segundo a minusculas y su es el tercero a mayusculas y el cuarto a minusculas...bueno aqui les dejo el codigo para que lo analizen</div><div><br /></div><div><br /></div><div>
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Del Crackme jfkener ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Crackme jfkener&lt;/h1&gt;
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
 let y=0,cadena,rev,x=0,digi="",edx=0,clave1="",clave2="",largo=nom.length;
 
 cadena=nom.split("");
 rev=cadena.reverse();
 cadena=rev.join(""); 
 
 for(x=0;x&lt;largo;x++)
 {
    digi=cadena.substr(x,1);
    edx=digi.charCodeAt()+largo;
    digi=String.fromCharCode(edx);
    if(y==0)
    {
       digi=digi.toUpperCase();
       y=1;
    }
    else
    {
        digi=digi.toLowerCase();
        y=0;
    }
    clave1+=digi;
 }
 
 for(x=0;x&lt;largo;x++)
 {
    digi=cadena.substr(x,1);
    edx=digi.charCodeAt()+3;
    digi=String.fromCharCode(edx);
    if(y==1)
    {
       digi=digi.toUpperCase();
       y=0;
    }
    else
    {
       digi=digi.toLowerCase();
       y=1;
    }
    clave2=digi+clave2;
 }
 document.getElementById("pass").value=clave1 + "-" + clave2; 
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  
  
  
</div><div><br /></div><div>bueno aqui una foto del generador de claves</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiD4n6UUaPbo_ngK7-JRWSrs5Fk2aP6TyHgbemi7UqpfT18N7nobB-wnsRSUDgvBjxsKQSz-3hwk8WD3EkcZ4Rn-3L0UhK8b__PYrWLUdrZk_sFD0GefjKEcw3ZF7PF05x8IdfybV5Kr4ZsH0rTd4jBBlL9k2Czb5DN0J31nuMo21Ky0wCl14VyecE4a_s/s614/sintitulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="198" data-original-width="614" height="206" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiD4n6UUaPbo_ngK7-JRWSrs5Fk2aP6TyHgbemi7UqpfT18N7nobB-wnsRSUDgvBjxsKQSz-3hwk8WD3EkcZ4Rn-3L0UhK8b__PYrWLUdrZk_sFD0GefjKEcw3ZF7PF05x8IdfybV5Kr4ZsH0rTd4jBBlL9k2Czb5DN0J31nuMo21Ky0wCl14VyecE4a_s/w640-h206/sintitulo.png" width="640" /></a></div><br /><div>bueno como puse el ejemplo de "polo" la clave para este es esta&nbsp; &nbsp;"SpSt-SrOr"&nbsp; asi que lo verificamos tomando una foto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgLvt_khGiXqmsSOPjfICvH2A_o0AfET8IPV3rTB5pxTE5BQP95YuRoCS5hPTHD4B_hsnVcnaUkAlTqO-ZC1zeOA8v0eMkgpleXR5dEoQLLMxaRz_HTPSx_VZl_fElvUJBGIDwrAD4O26UkE4E_IB1Mw7FQvOYXw5ZJn6WHo74WTMj1ampgC_sz_Fz90D4/s420/sintitulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="237" data-original-width="420" height="226" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgLvt_khGiXqmsSOPjfICvH2A_o0AfET8IPV3rTB5pxTE5BQP95YuRoCS5hPTHD4B_hsnVcnaUkAlTqO-ZC1zeOA8v0eMkgpleXR5dEoQLLMxaRz_HTPSx_VZl_fElvUJBGIDwrAD4O26UkE4E_IB1Mw7FQvOYXw5ZJn6WHo74WTMj1ampgC_sz_Fz90D4/w400-h226/sintitulo.png" width="400" /></a></div><br /><div>bueno creo que eso es todo espero les halla gustado saludos Flamer y si quieren probar el codigo solo copean y pegan en el bloc de notas y le ponen el nombre que sea pero con la extencion&nbsp; .html</div><div><br /></div></div><br />