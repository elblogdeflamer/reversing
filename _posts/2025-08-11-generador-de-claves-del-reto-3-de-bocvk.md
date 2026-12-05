---
layout: post
title: "Generador De Claves Del Reto 3 De Bocvk"
date: 2025-08-11
---

<p>Hola amigos hoy les traigo un reto que me paso mi amigo karmany por pedido mio le dije que me pasara algunos retos de los viejos pero solo me paso 3 en fin creo que en vez de enfocarme en los retos viejos deberia pasarme a los nuevos pero me gusta recordar viejos tiempos en fin aqui una foto del reto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhV_F7SyxH4MpVzsI7J6hsY1E07rTAYHrSwDI50AJttUdZ7OsqvhpQeywaxm6A6_JEZW_sy82wWtTJmofBHh0N_tcdlMy1UczcfvZP7cGLCMNnNABxg6YwGPfgvImwPgqjOhzf2QxyX3SJXiEWw8rogDHz7T7RB1UpAMsNkYsxsMkptxCbWtqpRIg8fv9w/s400/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="302" data-original-width="400" height="242" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhV_F7SyxH4MpVzsI7J6hsY1E07rTAYHrSwDI50AJttUdZ7OsqvhpQeywaxm6A6_JEZW_sy82wWtTJmofBHh0N_tcdlMy1UczcfvZP7cGLCMNnNABxg6YwGPfgvImwPgqjOhzf2QxyX3SJXiEWw8rogDHz7T7RB1UpAMsNkYsxsMkptxCbWtqpRIg8fv9w/s320/1.png" width="320" /></a></div><br /><p><br /></p><p>Como dice hay que ingresar un nombre y un serial mayor a 6 digitos si no nos manda ese error asi que me di a la tarea de crearle un generador de claves, use la fuerza bruta por que se me hizo complicado reversearlo y como verifica digito por digito y como son de 0 a 255 en el codigo ascii dije no tardara mucho en encontrar la clave solo tardara unos segundos bueno sin tanto rollo aqui una foto del generador de claves</p><p>&nbsp;</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgaR9MoVs_sMK0rIwd47pulTwwQDExybhztBunLiyfTccTMvvoUonsWdUw99WLyWsrPwzH0nTvCGLzFxX48jRWkxbXh-OeM_ipBVP5CuZ8J6szGTZwH3d5BbnpUiHnWGm3TIReZyBsRC-HNK9fIJPee-4t_-5-V7dmVW2zNc3sSQOz_-2lLoX_rka56SZk/s631/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="227" data-original-width="631" height="230" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgaR9MoVs_sMK0rIwd47pulTwwQDExybhztBunLiyfTccTMvvoUonsWdUw99WLyWsrPwzH0nTvCGLzFxX48jRWkxbXh-OeM_ipBVP5CuZ8J6szGTZwH3d5BbnpUiHnWGm3TIReZyBsRC-HNK9fIJPee-4t_-5-V7dmVW2zNc3sSQOz_-2lLoX_rka56SZk/w640-h230/1.png" width="640" /></a></div>asi que aqui les dejo el codigo completo en javascript y html para que lo analizen<p></p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Generador De Claves Crackme #3 de Bocvk  ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Crackme #3 de Bocvk&lt;/h1&gt;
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
 let y=0;x=0,digi="",edx=0,clave="",clave2="",d="";
 
 if(nom.length&gt;=6)
   { 
     for(x=0;x&lt;nom.length;x++)
     {
        digi=nom.substr(x,1);
   	edx=digi.charCodeAt()+2;
	edx=edx ^ 6;
	edx-=1;
	clave+=String.fromCharCode(edx); 
     }
  
     for(x=0;x&lt;clave.length;x++)
     {
        digi=clave.substr(x,1);
	for(y=0;y&lt;255;y++)
	{
           edx=y+3;
	   edx=edx ^ 9;
	   edx-=5;
	   d=String.fromCharCode(edx);
	   if(d==digi)
	   {
              clave2+=String.fromCharCode(y);
           }
        }
     }
     document.getElementById("pass").value=clave2; 
   }	 
   else
   {
       alert("El nombre debe ser mayor a 6 digitos");
   }
   
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

</code></pre></div>


<p></p><p>creo que con eso ya se dan una idea de como funciona el reto, es pero sea de su agrado saludos Flamer</p><p>la clave para Flamer es&nbsp;Xb]ai|</p><p>aqui una foto y si tiene errores me avisan</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEichky4HQDgJERw-IaQd8zLSyWkDDiKf2p8wmhfS4O8j1QKBA5wuG_VAEiPzVGUSyhA9U4TeQNRRjjEu9v8z7ygh9Em1CnhSNdzHR9z40HskEarahGP_MeQJnfiH4paXsswNiJqaHGtPeZidfRcrQh7iT1PAVY-gEna0bKdAIK-u7c357OQO5QNOkrNW78/s471/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="303" data-original-width="471" height="258" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEichky4HQDgJERw-IaQd8zLSyWkDDiKf2p8wmhfS4O8j1QKBA5wuG_VAEiPzVGUSyhA9U4TeQNRRjjEu9v8z7ygh9Em1CnhSNdzHR9z40HskEarahGP_MeQJnfiH4paXsswNiJqaHGtPeZidfRcrQh7iT1PAVY-gEna0bKdAIK-u7c357OQO5QNOkrNW78/w400-h258/1.png" width="400" /></a></div><br /><p><br /></p><p><br /></p><table cellpadding="0" class="cf gJ" role="presentation" style="-webkit-font-smoothing: antialiased; background-color: white; border-collapse: collapse; color: #777777; display: block; font-family: &quot;Google Sans&quot;, Roboto, RobotoDraft, Helvetica, Arial, sans-serif; font-size: 14px; margin-top: 0px; width: auto;"></table>