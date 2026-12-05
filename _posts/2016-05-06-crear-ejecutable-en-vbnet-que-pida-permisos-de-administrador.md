---
layout: post
title: "Crear Ejecutable En VB.Net Que Pida Permisos De Administrador"
date: 2016-05-06
tags: ["2016"]
---


En este nuevo tema les enseñare como crear un ejecutable que pida permisos de administrador, esto lo haremos en vb.net 2010.<br />
<br />
bueno primeramente abriremos el vb.net y elegimos la opción de crear un nuevo proyecto y elegimos una aplicación de windows así<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEghv9O_XAWJlMYJEYZPt85N1iuQVu_zUK-qYCs_ASMMWEitZ13fcd7Xb5LSCRFvl4AJx6Kvr_jnZaXhWKOMuTTdVjeMsADv7vOTbZYRhZ0ptH0JuSN7JgvyNDfIXQPyrNxE9S3Bz9hEH2o/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="276" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEghv9O_XAWJlMYJEYZPt85N1iuQVu_zUK-qYCs_ASMMWEitZ13fcd7Xb5LSCRFvl4AJx6Kvr_jnZaXhWKOMuTTdVjeMsADv7vOTbZYRhZ0ptH0JuSN7JgvyNDfIXQPyrNxE9S3Bz9hEH2o/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<br />
damos clic en aceptar, después de esto crearemos un formulario así como en la siguiente imagen<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-few-aZc29HNtjpcLPpDuDEvbnQ8mPTHWq3QEGCSDmNrByIZ7hEtgM6qt-hvk6tCAqVwMkU4UIDkVQAc1VrLohJGCp-qmiIPkJOFZ7Zw2b_PtQOJLkaX64iGO6rYUD_4hM0sSQL68wqs/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="257" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-few-aZc29HNtjpcLPpDuDEvbnQ8mPTHWq3QEGCSDmNrByIZ7hEtgM6qt-hvk6tCAqVwMkU4UIDkVQAc1VrLohJGCp-qmiIPkJOFZ7Zw2b_PtQOJLkaX64iGO6rYUD_4hM0sSQL68wqs/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<br />
<br />
sin cambiarle de nombre a los elementos del formulario, el botón se llamara "Button1" y el cuadro de texto "TextBox1".<br />
<br />
y como código pondremos esto<br />
<br />
<br />
<div style="overflow-x: scroll;overflow-y: hidden;background-color: #333;">
<pre class="prettyprint"><code class="js">Public Class Form1
    Private Sub Button1_Click(ByVal sender As System.Object, ByVal e As System.EventArgs) Handles Button1.Click
        FileCopy(Application.ExecutablePath, "C:\" &amp; TextBox1.Text &amp; ".exe")
        MsgBox("Copiado Exitoso...", vbExclamation, "Finalizado")
    End Sub
End Class

</code></pre></div>
<br />
ahora lo ejecutamos y pondremos en el cuadro de texto "El Clon" y daremos clic en el botón copiar<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiUBXm02Old_cXtA8xfBDQga0Wu5Sgiy3DEkiYarhjpUalZdAfv-DYM62HE6qUyXqfBxazKW8_SCk1ZaSfjKOdTupsBh5R-WEGB0wVDMZ8pUcDkAAsT3D_LpWKx_j8O_KYwPGOCLV_04Vs/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="148" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiUBXm02Old_cXtA8xfBDQga0Wu5Sgiy3DEkiYarhjpUalZdAfv-DYM62HE6qUyXqfBxazKW8_SCk1ZaSfjKOdTupsBh5R-WEGB0wVDMZ8pUcDkAAsT3D_LpWKx_j8O_KYwPGOCLV_04Vs/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<br />
y como ven nos manda un error que dice "<span style="color: red;">Acceso Denegado</span>" o sea que no tenemos permiso<br />
<br />
así que para eso haremos lo siguiente, daremos clic en proyecto y después en propiedades<br />
<br />
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhi6-M_CTCGlckaZN40pd-JpxUVcotaJhxMxYjAkmf-9SKxL-NiO-4H56OKuzpUQ43IUKP_DbEeEAQh42BBprLJzJf4UQrH8hdTMRm5_2LevrllUxQQRzBNwgEySjEP1hfIpZYAsLxxoms/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="241" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhi6-M_CTCGlckaZN40pd-JpxUVcotaJhxMxYjAkmf-9SKxL-NiO-4H56OKuzpUQ43IUKP_DbEeEAQh42BBprLJzJf4UQrH8hdTMRm5_2LevrllUxQQRzBNwgEySjEP1hfIpZYAsLxxoms/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<div class="separator" style="clear: both; text-align: center;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
ahora daremos clic en aplicación y luego en ver configuración de windows</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhFPegwM80I9ls4Z2I3kJorTPhws8Y0ztkDali662nRGTfLuyOc3Tjt5C-mYmoHLYC72FQceKTZU50Fdtwscp-nmayc9aVE3YwcmBoYWXI5x6KAAj2ZpEeszhaFN9HddhMH0mlj22H-A7s/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="191" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhFPegwM80I9ls4Z2I3kJorTPhws8Y0ztkDali662nRGTfLuyOc3Tjt5C-mYmoHLYC72FQceKTZU50Fdtwscp-nmayc9aVE3YwcmBoYWXI5x6KAAj2ZpEeszhaFN9HddhMH0mlj22H-A7s/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
y nos aparecerá una ventana llamada app.manifest, donde modificaremos la linea:</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
&lt;requestedExecutionLevel level="<span style="color: red;">asInvoker</span>" uiAccess="false" /&gt;</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
donde solo cambiaremos la palabra "asInvoker" por esta otra &nbsp;"requireAdministrator" &nbsp;y nos quedara así:</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
&lt;requestedExecutionLevel level="<span style="color: blue;">requireAdministrator</span>" uiAccess="false" /&gt;</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
después de esto aguardamos los cambios y ejecutamos el programa, donde nos aparecerá la siguiente ventana</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBryvY09uZ7OXufrfJDaUjATOtGg9g7JQgTCkxaXY7XldzdAlGufk4ztOeZ0acAclqf_vAkTRJrX7BqRuTGHpauQWNtx6UQgUmBtemZWVpTXp4P3cJfxDQDUXea0oGxFqVNpV9hGoN32Y/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="205" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBryvY09uZ7OXufrfJDaUjATOtGg9g7JQgTCkxaXY7XldzdAlGufk4ztOeZ0acAclqf_vAkTRJrX7BqRuTGHpauQWNtx6UQgUmBtemZWVpTXp4P3cJfxDQDUXea0oGxFqVNpV9hGoN32Y/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
y le daremos clic en reiniciar con otras credenciales, acto seguido se reiniciara el vb.net y nos pedirá permiso de administrador.</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
ya que se reinicio ejecutamos nuestro programa y en el cuadro de texto pondremos como nombre</div>
<div class="separator" style="clear: both; text-align: left;">
"El Clon" y daremos clic en el botón copiar</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUxYts8-jc8I_G2JPhtnxruCWeDl4bYLhMMJrzSqdOvpI6KxmJOLa5GmaVetfatqtm0OFX44JeM7xe4jQnZ_ukFueiO0fFAhlM6b4IceQQRo3WxPNBNBVqsyIBLSyWcx9YiUzUwpl-Diw/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="257" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUxYts8-jc8I_G2JPhtnxruCWeDl4bYLhMMJrzSqdOvpI6KxmJOLa5GmaVetfatqtm0OFX44JeM7xe4jQnZ_ukFueiO0fFAhlM6b4IceQQRo3WxPNBNBVqsyIBLSyWcx9YiUzUwpl-Diw/s320/Sin+t%25C3%25ADtulo.png" width="320" /></a></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
como ven nos manda el cartelito de copiado con éxito, así que visitaremos la unidad C:\ para ver si se creo la copia llamada "El Clon"</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: center;">
<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjDi3uQVI5-5v2IGu2JMiIshm3tMh9pZCrEaEpCDxhr8NYW68lI19fLdpvnV4uV8aRhlaJYHLZI6QRaPBqywtsQ5tH4yy0WITJq_pUf1NuuMZqU2Ce9DmXSZQgrRHlB_nBtWGf-oJfrUBk/s1600/Sin+t%25C3%25ADtulo.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" height="245" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjDi3uQVI5-5v2IGu2JMiIshm3tMh9pZCrEaEpCDxhr8NYW68lI19fLdpvnV4uV8aRhlaJYHLZI6QRaPBqywtsQ5tH4yy0WITJq_pUf1NuuMZqU2Ce9DmXSZQgrRHlB_nBtWGf-oJfrUBk/s400/Sin+t%25C3%25ADtulo.png" width="400" /></a></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
como ven si se creo la copia llamada "El clon" y si observan el icono del programa tiene un escudo, el cual quiere decir que cada vez que se ejecute pedirá permiso de administrador</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
bueno amigos creo que eso es todo y espero les halla gustado</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
saludos Flamer &nbsp;</div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: left;">
<br /></div>
<div class="separator" style="clear: both; text-align: right;">
<br /></div>
<div class="separator" style="clear: both; text-align: right;">
<br /></div>
<br />
<br />
<br />
<br />
<br />
<br />