---
layout: post
title: "Generador de claves del reto 1 de Alfa por Flamer en javascript"
date: 2025-08-03
---

<p>Hola amigos hoy les traigo un generador de claves para el reto de alfa, el codigo esta hecho en javascript si lo quieren probar solo copean y pegan el el bloc de notas y la aguardan con la extension .html</p><p>bueno primero una foto del reto, otra cosa este reto tiene tiempo que se publico pero como me gustan este tipo de retos asi que aqui se los traigo&nbsp;</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgkZsKpyU71xT_wb4TboDOheI5klyGElxDfhSNrrOq7T95CCjXzxzo4jbzN6aAVg87DXfmOgCSWckoM3G3Q14hDmZQrV5T-qnmKbyRjFV2SM23tNDPzcz-xcA8nToTozPWbq0YdYc0eiP4T6s2pKgyYxS0ZpZhxUK5agqn1ZCNyAe_Z-0TAlSPN0mkOoZ0/s295/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="156" data-original-width="295" height="156" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgkZsKpyU71xT_wb4TboDOheI5klyGElxDfhSNrrOq7T95CCjXzxzo4jbzN6aAVg87DXfmOgCSWckoM3G3Q14hDmZQrV5T-qnmKbyRjFV2SM23tNDPzcz-xcA8nToTozPWbq0YdYc0eiP4T6s2pKgyYxS0ZpZhxUK5agqn1ZCNyAe_Z-0TAlSPN0mkOoZ0/s1600/1.png" width="295" /></a></div><br />&nbsp;bueno si ingresamos el nombre y la contraseña a parece esto<p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiTluqM98GzwjIoQv8TEeOdFLQX9d8pP44q_8nW8PBUFfN9BtFwmQIqomUHOQPB8-GAmErk5ptomwTUhR8UyQqY9euQ4nSzkBOapIli-KUVBrHybgtiQMm5wnI4jf6tgzBvPn9jlLbFiFafHYNgWE1eURYXJej1zagsv2vmRgAfXVYXe4BzAtH3xq7Ye5M/s287/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="138" data-original-width="287" height="138" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiTluqM98GzwjIoQv8TEeOdFLQX9d8pP44q_8nW8PBUFfN9BtFwmQIqomUHOQPB8-GAmErk5ptomwTUhR8UyQqY9euQ4nSzkBOapIli-KUVBrHybgtiQMm5wnI4jf6tgzBvPn9jlLbFiFafHYNgWE1eURYXJej1zagsv2vmRgAfXVYXe4BzAtH3xq7Ye5M/s1600/1.png" width="287" /></a></div><br /><p>asi que aqui esta el codigo en html</p><p>

</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 1 De alfa   ...:::By Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;h1&gt;Keygen Crackme 1 De alfa   ...:::By Flamer:::...&lt;/h1&gt;
Nombre:&amp;nbsp&amp;nbsp&amp;nbsp &lt;input type="text" id="nick" size='50' style="text-align:center;"&gt;&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;
Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp &lt;input type="text" id="pass" size='50' style="text-align:center;"&gt;&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" id="102" value="Generar" onclick="genera()"&gt;
&lt;input type="button" id="104" value="Limpiar" onclick="limpia()"&gt;
&lt;/center&gt;
&lt;script&gt;
function limpia()
{
   document.getElementById("nick").value="";
   document.getElementById("pass").value="";
}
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
function genera()
{
  let x,suma=0,res1,res2,nom,digi;
   nom=document.getElementById("nick").value;
   res1=nom.length;

   for(x=0;x&lt;res1;x++)
   {
      digi=nom.substr(x,1);
      suma+=digi.charCodeAt();
   }

   res1 = res1 * 5;
   res2 = res1 * 5;

   res2 = res1.toString() + res2.toString();

   res1 = parseInt(res2) * 5;
   res2 = res2.toString() + res1.toString();

   res2 = res2 - suma;
   document.getElementById("nick").value=nom; 
   document.getElementById("pass").value=res2;

}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>



<p></p><p>el codigo se los dejo para que lo analisen y vean como es que el reto crea el serial dado segun su nombre y asi que lo ejecutamos y esta es su apariencia</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhDGqV0VVeyK76In9kbpgSewEnBBKYLdN23W3Dae42vDKhLZu1ofclbxQ6dha-mN1vIzRmEE8944qTGPHQQ7lT7tw7ThedHzqqU7zxBiqrWLwxcJqsi2ZWX4Wuso7PVUuiUoRouI5l6FuF8WMeZ-hZOvUc_ktLPEvxED4CkAUu5Srb-md-VIwVXtZF7EKI/s699/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="207" data-original-width="699" height="190" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhDGqV0VVeyK76In9kbpgSewEnBBKYLdN23W3Dae42vDKhLZu1ofclbxQ6dha-mN1vIzRmEE8944qTGPHQQ7lT7tw7ThedHzqqU7zxBiqrWLwxcJqsi2ZWX4Wuso7PVUuiUoRouI5l6FuF8WMeZ-hZOvUc_ktLPEvxED4CkAUu5Srb-md-VIwVXtZF7EKI/w640-h190/1.png" width="640" /></a></div>asi que ingresamos el nombre y serial y aparece lo siguiente<div><br /><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhaLb7xB2F1I4llxyOb7_mi4ab0Q8iywgcxgS2i-CDYFx_YJ76rt-iVFJHVZXzCb7mkmupspBx5mIpUTnMpV2XRCoLv5gQggGxYpUsR66GlSXrToOxPvtMMlUKlEYJgJm2AcCcFyq4fMKMzh0Lw-sV-sY9oCtp0qt42CvqAGjSYd_hL56ysgQ3dCXj7K5c/s309/1.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="159" data-original-width="309" height="159" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhaLb7xB2F1I4llxyOb7_mi4ab0Q8iywgcxgS2i-CDYFx_YJ76rt-iVFJHVZXzCb7mkmupspBx5mIpUTnMpV2XRCoLv5gQggGxYpUsR66GlSXrToOxPvtMMlUKlEYJgJm2AcCcFyq4fMKMzh0Lw-sV-sY9oCtp0qt42CvqAGjSYd_hL56ysgQ3dCXj7K5c/s1600/1.png" width="309" /></a></div><br /><div>bueno espero les guste y como saben no puedo explicar como se hace para encontrar el serial valido usando un debugger ya que me borran el blog, aver si no me lo borran publicando asi jajajaja bueno saludos Flamer</div><div><p><br /></p></div></div>