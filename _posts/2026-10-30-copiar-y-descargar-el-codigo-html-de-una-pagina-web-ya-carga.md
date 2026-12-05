---
layout: post
title: "Copiar y Descargar el Codigo HTML De Una Pagina Web Ya Cargada"
date: 2026-10-30
---

<div><div>Hola amigos hoy veremos como descargar el código fuente de una página web ya sé que si damos clic derecho y ver código fuente se puede ver y copiar, pero que pasa si lo hacemos así no podemos descargar los elementos que se cargan después eso se puede ver si damos clic derecho y luego en inspeccionar, hay veremos elementos que se cargaron después, me refiero al código DOM (Document Object Model o Modelo de Objetos del Documento)</div><div><br /></div><div>Para hacer esto seme ocurrió probar este código primero, lo probé en una página de Instagram</div></div><div><br /></div><div>






<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">const code = document.documentElement.outerHTML;
const a = document.createElement('a');
   a.href = 'data:text/plain;charset=utf-8,' + encodeURIComponent(code);
   a.download = 'pagina.html'; 
   a.click();
</code></pre></div>











</div><div><br /></div><div>Si se descarga pero si aparece esta ventana</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMcmrZgrRBhxDC4HBiJRO7Od9goyjkXaRLgoY2p2nOYgL8ZEslNScgTR0TA52xk01JJhUwUyCTBuu1CN_YDSHJzsEMf6Hz7XG9yOAtpDmzjuz_qa-e8JwCyk-AxT-RYkGTpkxS_-wnHOMMvLJQumtW6KVzsXc1sfrys7M6-5I7RFS4InmLeWxcJSFL2Fk/s945/Captura%20de%20pantalla%202026-10-30%20135923.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="532" data-original-width="945" height="180" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMcmrZgrRBhxDC4HBiJRO7Od9goyjkXaRLgoY2p2nOYgL8ZEslNScgTR0TA52xk01JJhUwUyCTBuu1CN_YDSHJzsEMf6Hz7XG9yOAtpDmzjuz_qa-e8JwCyk-AxT-RYkGTpkxS_-wnHOMMvLJQumtW6KVzsXc1sfrys7M6-5I7RFS4InmLeWxcJSFL2Fk/s320/Captura%20de%20pantalla%202026-10-30%20135923.png" width="320" /></a></div><br /><div>Aparece porque yo tengo configurado el navegador así, y si aparece se me pierde el mause... Pero solo doy en enter y se descarga y listo ya tenemos el código completo... Pero ami seme ocurrió otro método y lo cale en la página de Instagram con una ventana de incógnito, para eso nos iremos a Instagram a cualquier perfil y damos clic derecho y luego en inspeccionar</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgJJ2F4r2DLHxKc38uwy7AfmiRQb-ym0GGSDALPEL8nbCkmRWe14WWWVaPY5Z4GMyBCf9vU1GnqJVcsuEnE0UP8NIdzI59Rn6XwdXecFj5knlG7-gOWMVRPIKSLmmeZ4AxT3QVKyXtFimFvHZfsB1Qbm1A-kbw73INRmpQITE9bnvZbMx6GqeoBjNZXRTc/s840/Captura%20de%20pantalla%202026-10-30%20140436.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="802" data-original-width="840" height="306" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgJJ2F4r2DLHxKc38uwy7AfmiRQb-ym0GGSDALPEL8nbCkmRWe14WWWVaPY5Z4GMyBCf9vU1GnqJVcsuEnE0UP8NIdzI59Rn6XwdXecFj5knlG7-gOWMVRPIKSLmmeZ4AxT3QVKyXtFimFvHZfsB1Qbm1A-kbw73INRmpQITE9bnvZbMx6GqeoBjNZXRTc/s320/Captura%20de%20pantalla%202026-10-30%20140436.png" width="320" /></a></div><br /><div><br /></div><div>Después nos iremos a la pestaña consola y borramos lo que hay así</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhA8pCUSNUol5yhC-z16EJxn9ROddWFLbppM4xvzRKm6PWsLfvqEluUxE0DUFqbHNwYAfm-SMDW_2b1Bw7_5E-HJrKRvqZSW7eSE3ry4xINZ2HikMqWokbPzE5LEaF5d0DzTQ8lRJCRqWSyF3r6CIwYovMmUqCkW1PTi73-J1RdY39hXTe64MVPUItxEmk/s1047/Captura%20de%20pantalla%202026-10-30%20140923.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="566" data-original-width="1047" height="173" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhA8pCUSNUol5yhC-z16EJxn9ROddWFLbppM4xvzRKm6PWsLfvqEluUxE0DUFqbHNwYAfm-SMDW_2b1Bw7_5E-HJrKRvqZSW7eSE3ry4xINZ2HikMqWokbPzE5LEaF5d0DzTQ8lRJCRqWSyF3r6CIwYovMmUqCkW1PTi73-J1RdY39hXTe64MVPUItxEmk/s320/Captura%20de%20pantalla%202026-10-30%20140923.png" width="320" /></a></div><br /><div><br /></div><div>Ahora copeamos el siguiente código y lo pegamos en la consola....<span style="color: red;">NOTA: yo estoy desde una ventana de incógnito, no por miedo, sino por mi privacidad... no peguen códigos de desconocidos en la consola si no saben lo que hace, ya que como dice el mensaje pueden ser víctimas de robo de cuenta,</span> seguimos&nbsp;</div><div><br /></div><div>


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">const code = document.documentElement.outerHTML; 
document.write('&lt;textarea id="log" style="width:70%; height:400px;"&gt;&lt;/textarea&gt;');
document.getElementById('log').value = code;

const boton = document.createElement('button');
boton.textContent = 'Copiar El Codigo HTML';
boton.onclick = () =&gt; navigator.clipboard.writeText(code);
document.body.appendChild(boton);
</code></pre></div>











</div><div><br /></div><div>Este código ya no descargará el código, lo que hace es crear un cuadro de texto con el código HTML adentro y aparte un botón para copiarlo aquí lo muestro</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdZtgCFglXY1sS2_dKz85lX034kUsSLJIaFCAY1qIRYQQo3ciVCtJq_1GsqpUjdIdR_sm5MPrviNKLBvZkMFVNNGhJ5GOqFSUji1tHgFsotM4Fie3qs7Nlne7rvu_ostOHLIEvHgfV5SqjoHLmtMKCbNT9W2BEYOKuaUNVcml2cNM8j6W-nmf-H96kCN4/s1579/Captura%20de%20pantalla%202026-10-30%20141440.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="557" data-original-width="1579" height="141" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjdZtgCFglXY1sS2_dKz85lX034kUsSLJIaFCAY1qIRYQQo3ciVCtJq_1GsqpUjdIdR_sm5MPrviNKLBvZkMFVNNGhJ5GOqFSUji1tHgFsotM4Fie3qs7Nlne7rvu_ostOHLIEvHgfV5SqjoHLmtMKCbNT9W2BEYOKuaUNVcml2cNM8j6W-nmf-H96kCN4/w400-h141/Captura%20de%20pantalla%202026-10-30%20141440.png" width="400" /></a></div><br /><div><br /></div><div>Solo damos clic en copiar y lo pegamos en el bloc de notas y aguardamos como "pagina.html" y veremos lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhL3GW3-BttgaCCzJV1GhCuszNf5Gf7b9YSZuopOt7NO_C5UBhrEN6npAdiX-UmjhP9YMJNwI856EYiPYVDPjgyR_OnPk8jjMV7SZqIVa7_ZOl63bvNOClNek825QCvNqyA5_B5zErADKnNblHO4T0N1U88V68VPiFlJNZqhzhjTlfebG-QrCM6yNLDN80/s1416/Captura%20de%20pantalla%202026-10-30%20141724.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="981" data-original-width="1416" height="222" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhL3GW3-BttgaCCzJV1GhCuszNf5Gf7b9YSZuopOt7NO_C5UBhrEN6npAdiX-UmjhP9YMJNwI856EYiPYVDPjgyR_OnPk8jjMV7SZqIVa7_ZOl63bvNOClNek825QCvNqyA5_B5zErADKnNblHO4T0N1U88V68VPiFlJNZqhzhjTlfebG-QrCM6yNLDN80/s320/Captura%20de%20pantalla%202026-10-30%20141724.png" width="320" /></a></div><br /><div><div>Como vemos nos muestra las imágenes y lo demás, esto no pasaría si damos clic derecho, ver código fuente y copiar tal código</div><div><br /></div><div>Bueno eso es todo saludos Flamery podría haberlo hecho en Node.js o Python, pero no mejor preferí hacerlo de forma manual...y otra cosa son cosas simples las que enseño, ya que no soy profesional no me considero uno, soy tan solo un novato que está aprendiendo y publica lo que está aprendiendo</div></div>