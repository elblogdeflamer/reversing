---
layout: post
title: "Crear formulario de acceso con captcha y PHP"
date: 2025-02-26
---

<p>Hola amigos hoy vamos a crear un formulario de acceso con captcha, es muy sensillo solo copean el codigo en bloc de notas y otra cosa deberan de tener instalado el XAMPP el cual trae el apache y php entre otras herramientas si no saben como instalarlo les dejo el link de como instalarlo en una publicacion anterior que hice</p><p><a href="https://elblogdeflamer.blogspot.com/2023/03/descargar-e-instalar-xampp-64-bits.html">https://elblogdeflamer.blogspot.com/2023/03/descargar-e-instalar-xampp-64-bits.html</a><br /></p><p>bueno ya instalado copeamos el siguiente codigo en el bloc de notas y lo aguardamos en la ubicacion</p><p>C:\xampp\htdocs</p><p>yo le puse como nombre hola.php y asi quedaria el codigo, otra cosa&nbsp; la clave del captcha para este codigo hola.php es esta siguiente...Nota mas abajo biene como obtener la clave</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhaZZH4pTcqN5ridcu3OOB3hzZRs1wsYZdcFS4c7ZxN0-eEHd-6gKiFhyXxon5fnhD7JjoebIvvH-eLd-NBmRrYhmNATjjJe7TLAdYtEDkxUeZvB5HCI5cWti0v0K8iohhO9Q1tDggpldAAcWwv9px1ybK7MnmN-tCEy2VOCR_SJ2tVsKLX1Zhxz6BmU6o/s1073/1.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="745" data-original-width="1073" height="268" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhaZZH4pTcqN5ridcu3OOB3hzZRs1wsYZdcFS4c7ZxN0-eEHd-6gKiFhyXxon5fnhD7JjoebIvvH-eLd-NBmRrYhmNATjjJe7TLAdYtEDkxUeZvB5HCI5cWti0v0K8iohhO9Q1tDggpldAAcWwv9px1ybK7MnmN-tCEy2VOCR_SJ2tVsKLX1Zhxz6BmU6o/w386-h268/1.png" width="386" /></a></div><br /><p><br /></p><pre class="prettyprint"><span style="color: blue;">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;login&lt;/title&gt;
&lt;script src="https://www.google.com/recaptcha/api.js" async defer&gt;&lt;/script&gt;'CAMPO OBLIGATORIO
&lt;/head&gt;
&lt;body&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;form action="login.php" method="post"&gt;
nombre:&lt;input type="text" value="" name="nom"&gt;&lt;br&gt;&lt;br&gt;
Contraseña:&lt;input type="text" value="" name="pass"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="submit" value="Entrar"&gt;
&lt;div class="g-recaptcha" data-sitekey="6Lcy0-IqAAAAAEsjwexDwAJ-1uucQYzgeTBT8JQ_"&gt;&lt;/div&gt;'AQUI LA CLAVE DEL CAPTCHA&lt;/form&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;</span></pre><p>y como ven el formulario manda la informacion a la pagina login.php y asi nos quedaria el codigo de este, otra cosa la clave para del captcha es esta</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifNFCeivV6ymmPe3ATtAZm3ByI8lFiOj2Tuuqa22dtR66m-PgCRK4kCe5CzUQ79dWZ6Urpp8jCOzEM5uIv-K4_llHem3Tqdco-Qgr3He8nXhepPtK1pQZXbF56bKsBqtxg53Nwf01N8hANq5uwTNRVjAseHZebdnJKwU7NlKh7CuysKwIG45T3dwPv-iQ/s1073/2.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="745" data-original-width="1073" height="272" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifNFCeivV6ymmPe3ATtAZm3ByI8lFiOj2Tuuqa22dtR66m-PgCRK4kCe5CzUQ79dWZ6Urpp8jCOzEM5uIv-K4_llHem3Tqdco-Qgr3He8nXhepPtK1pQZXbF56bKsBqtxg53Nwf01N8hANq5uwTNRVjAseHZebdnJKwU7NlKh7CuysKwIG45T3dwPv-iQ/w392-h272/2.png" width="392" /></a></div><br /><p><br /></p><p>
  
</p><pre class="prettyprint"><code class="js"><span style="color: blue;">
&lt;?php
$nombre=$_POST['nom'];
$contraseña=$_POST['pass'];
$ip=$_SERVER['REMOTE_ADDR'];
$captcha=$_POST['g-recaptcha-response'];
</span><span style="color: red;">$clavesecreta="</span><span style="color: #ff00fe;">6Lcy0-IqAAAAALro9NMrthncfLtOE0GyHh3gWrWK</span><span style="color: red;">";'AQUI LA CLAVE DEL CAPTCHA</span><span style="color: blue;">

$respuesta=file_get_contents("https://www.google.com/recaptcha/api/siteverify?secret=$clavesecreta&amp;response=$captcha&amp;remoteip=$ip");

$datos=json_decode($respuesta,TRUE);

if(!$datos['success'])
{
	echo "Error verificar captcha";
}
else
{
	if(empty($nombre) || empty($contraseña))
	{
		echo "Error campos vacios";
	}	
	else if($nombre=="Flamer" &amp;&amp; $contraseña=="123456789")
	{
		echo "Acceso Consedido";
	}	
	else
    {
		echo "Error de datos";
	}		
}	
?&gt;
</span></code></pre>
  
  
<p></p><p>asi se mira la pagina del hola.php</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj2FEeJg8Z1faIYCbs-pgzeNbxJ6or0anuPKjhg_MHZFEDanx7eGqe1Q7KSmZ9BnfDgpGCtWl4IbHlVOKHhX0MVDv3maxoPlHID1k4GLpmuVkZS90PZpVY6sQWwSlXhADoudLOspuzrY9SzsqGOzGD9QSgSfe6BxmuVgQUt33oeJi0I_8Gawyd1zB0zjp0/s808/ggg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="414" data-original-width="808" height="200" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj2FEeJg8Z1faIYCbs-pgzeNbxJ6or0anuPKjhg_MHZFEDanx7eGqe1Q7KSmZ9BnfDgpGCtWl4IbHlVOKHhX0MVDv3maxoPlHID1k4GLpmuVkZS90PZpVY6sQWwSlXhADoudLOspuzrY9SzsqGOzGD9QSgSfe6BxmuVgQUt33oeJi0I_8Gawyd1zB0zjp0/w389-h200/ggg.png" width="389" /></a></div><br /><p>ahora les dire como obtener las claves para la captcha nos iremos a esta pagina</p><p><a href="https://www.google.com/recaptcha/admin/create">https://www.google.com/recaptcha/admin/create</a><br /></p><p><br /></p><p>aqui nos aparecera lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgN12kPxw3YJda48ExEwLXEFyPJUUIvxgyhxIVKqG0jhRYdF4j49dvtdrUAaA40XdonPBpCb5iVywgO6AkwPDcY3kLWP3GIct3O_Y3kO5VIWGW0qGC_GO3HlXrVY-YiZ1dw1lfuiZZsALYz5BM14xgXSGVLKrpzbYsGAR2o2EGd1kWxZSQOthX9q0b0jpc/s813/ggg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="813" data-original-width="742" height="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgN12kPxw3YJda48ExEwLXEFyPJUUIvxgyhxIVKqG0jhRYdF4j49dvtdrUAaA40XdonPBpCb5iVywgO6AkwPDcY3kLWP3GIct3O_Y3kO5VIWGW0qGC_GO3HlXrVY-YiZ1dw1lfuiZZsALYz5BM14xgXSGVLKrpzbYsGAR2o2EGd1kWxZSQOthX9q0b0jpc/w365-h400/ggg.png" width="365" /></a></div><br /><p><br /></p><p>aqui ponen la etiqueta, el tipo y el dominio yo puse localhost y 127.0.0.1 por que estoy trabajando en mi propia maquina su su idea es poner la captcha en una pagina deberan poner el dominio hay en ese campo, bueno le dan en enviar y les aparesera las claves</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-iZsLlRu9R7FKN2eDNGSjuanh4l-lFSHA9BU-7IxSCODcnDyUkhrKtFwlafUjWNZWfeZmu2kgGWpiqKlzwdjmcPE_lj_BEPiKvUGpjnC8PnKyFBW8Cb4mNHEXbcbfp8yWKE6RUXponqlNqa9m7fwd_erJiYlcSZ6JOiR1U8VGygRCvEpo0whrM3Lpz_g/s1073/ggg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="745" data-original-width="1073" height="340" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-iZsLlRu9R7FKN2eDNGSjuanh4l-lFSHA9BU-7IxSCODcnDyUkhrKtFwlafUjWNZWfeZmu2kgGWpiqKlzwdjmcPE_lj_BEPiKvUGpjnC8PnKyFBW8Cb4mNHEXbcbfp8yWKE6RUXponqlNqa9m7fwd_erJiYlcSZ6JOiR1U8VGygRCvEpo0whrM3Lpz_g/w490-h340/ggg.png" width="490" /></a></div>esas son las claves no deberan de compartirlas si piensan agragarlas en un sitio, yo las eliminare solo las hise para este texto asemos lo siguiente<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhP4ieHqsq8YumeuqcpmZCnturikWQujqFfM5guGLt41rwNLjaqg4PozD66WJUPPNo0u6arqdIU-bULf-HCDOB37A4nz-sRusc-EURN4_YDqwszFizuMUa-ZfC3nLa0hEGKi15wlfqV9aW29cXmlZ4XqZOFlqJyqC59vJaNKuwJBXpY0tXsS79UtqVLz5Y/s1073/ggg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="521" data-original-width="1073" height="197" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhP4ieHqsq8YumeuqcpmZCnturikWQujqFfM5guGLt41rwNLjaqg4PozD66WJUPPNo0u6arqdIU-bULf-HCDOB37A4nz-sRusc-EURN4_YDqwszFizuMUa-ZfC3nLa0hEGKi15wlfqV9aW29cXmlZ4XqZOFlqJyqC59vJaNKuwJBXpY0tXsS79UtqVLz5Y/w407-h197/ggg.png" width="407" /></a></div><br /><div><p>&nbsp;clic en configuraciones y despues clic en eliminar</p><p></p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihyphenhyphenVu40VEgeNIgT7R1BjHMFpIgSqzgzEGMgyuGxzQmf54ob3j06IDJq5T2euMR-ndJJtFG5eSCHILM0l_e58wen-eWgbNT84JZquLuuOfU-V8Bap5n0AWGehHj-OmPV-Jg4hdlT4D3pRc5F-xIlSNijI__YolJ8G0l8_YRVgPGEQnre6t8l-lfNnUgebM/s1877/ggg.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="655" data-original-width="1877" height="196" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihyphenhyphenVu40VEgeNIgT7R1BjHMFpIgSqzgzEGMgyuGxzQmf54ob3j06IDJq5T2euMR-ndJJtFG5eSCHILM0l_e58wen-eWgbNT84JZquLuuOfU-V8Bap5n0AWGehHj-OmPV-Jg4hdlT4D3pRc5F-xIlSNijI__YolJ8G0l8_YRVgPGEQnre6t8l-lfNnUgebM/w560-h196/ggg.png" width="560" /></a></div><br />&nbsp;<p></p><p>bueno yo ya las elimine, otra cosa las contraseña y el nombre deberian ir en la base de datos pero yo solo hice esto para el ejemplo...si hay errores por favor avisar</p><p><br /></p><p>bueno saludos y espero les halla gustado saludos flamer</p><p><br /></p></div>