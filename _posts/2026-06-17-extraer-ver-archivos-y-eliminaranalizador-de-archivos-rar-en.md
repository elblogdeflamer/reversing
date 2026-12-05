---
layout: post
title: "Extraer, Ver Archivos y Eliminar....Analizador De Archivos Rar en javascript y HTA"
date: 2026-06-17
---

<div>Hola amigos hoy veremos un simple código que hice en JavaScript, pero esta vez no es con HTML sino que está en hta porque en HTML no se puede usar comandos de consola, también le pedí a la IA que me hiciera una versión y para acabarla ella la hizo mejor que yo, así que son 2 códigos, pero la de la IA es un poco más reducida ya verán porque, primero les dejo una foto del mío y como funciona</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgECnrX6-mas3C6hYpFbWwKB38LgUgFwAvMYS2H7Soszd4K4KrfJP1UEpZrEB0TUqVUlUTusf9khRHHKOk4NusQhMcwBKmBsOybGfz84qoPUlJeTyKnhvg3Fpic5fH0PJeTyUSDnLOo5YIdZIH5QzOMFHNTY6jxy_gbSZSzSRLzn1fAVX5wiwvEuR6akbU/s1168/Captura%20de%20pantalla%202026-06-17%20134251.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="665" data-original-width="1168" height="364" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgECnrX6-mas3C6hYpFbWwKB38LgUgFwAvMYS2H7Soszd4K4KrfJP1UEpZrEB0TUqVUlUTusf9khRHHKOk4NusQhMcwBKmBsOybGfz84qoPUlJeTyKnhvg3Fpic5fH0PJeTyUSDnLOo5YIdZIH5QzOMFHNTY6jxy_gbSZSzSRLzn1fAVX5wiwvEuR6akbU/w640-h364/Captura%20de%20pantalla%202026-06-17%20134251.png" width="640" /></a></div><br /><div>Damos en el botón examinar y elegimos el archivo rar y después damos en el botón ver archivos y se muestra lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihOTMDqkTQ3uZEZa3cKHhOQRQ5zIT7ltNQfDEhkNACq4E19PNR5EZEMjg-qk_DyJAvtIbBJaiMIcwxJE5dq_MyR-VvFXetWZ3JXFrqMMf8W2CH4BYEXiRo_OcmYA3cA4Hmmdt2THzDWypOzkfx5mPAbpYylfzfrI3ggXksVwSjA4zhLTjGmZXHqj6JpGc/s950/Captura%20de%20pantalla%202026-06-17%20134505.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="658" data-original-width="950" height="444" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihOTMDqkTQ3uZEZa3cKHhOQRQ5zIT7ltNQfDEhkNACq4E19PNR5EZEMjg-qk_DyJAvtIbBJaiMIcwxJE5dq_MyR-VvFXetWZ3JXFrqMMf8W2CH4BYEXiRo_OcmYA3cA4Hmmdt2THzDWypOzkfx5mPAbpYylfzfrI3ggXksVwSjA4zhLTjGmZXHqj6JpGc/w640-h444/Captura%20de%20pantalla%202026-06-17%20134505.png" width="640" /></a></div>Ahora si queremos extraer todo solo damos clic en el botón que dice eso, ese botón no lo explicaré ya que sale de sobra, los que voy a explicar son los otros 3, bueno empecemos si queremos extraer un archivo primero seleccionamos el nombre del archivo y damos en copiar, para después pegarlo en el cuadro de texto así.<div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVaX-TBgAp9OOaAOPMIKx_NJJkWxIWN9Vvtz64HuONdOQySclZwLPu42CFXnIOwa_wts8AvSIR_uXo-A8qc9iJwVYUEFsBUJx3SXOvWIByLrlKvCP12QMD74Y5CZ9EG2gqa_EDjLqfrgukMX_UbGJ4r-SvY7Qgx1uVtsdDQHYci4gWWCJi3oRsa-N2HhM/s990/Captura%20de%20pantalla%202026-06-17%20134936.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="628" data-original-width="990" height="406" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVaX-TBgAp9OOaAOPMIKx_NJJkWxIWN9Vvtz64HuONdOQySclZwLPu42CFXnIOwa_wts8AvSIR_uXo-A8qc9iJwVYUEFsBUJx3SXOvWIByLrlKvCP12QMD74Y5CZ9EG2gqa_EDjLqfrgukMX_UbGJ4r-SvY7Qgx1uVtsdDQHYci4gWWCJi3oRsa-N2HhM/w640-h406/Captura%20de%20pantalla%202026-06-17%20134936.png" width="640" /></a></div>&nbsp;<br /><div>después damos clic en extraer y pegamos en el cuadro de texto que aparecerá</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgrUFN9uq9pyOroMKqlgUT35ZRluUbYQBO0kIT5U95K9LlNeCbEsEuov5v0XQlLj29_JK6SwlFZc5_OZGUq1SIRbFS9FNX7sfxOD1gJ4EoJO1blJXONp-I5IqC3sMy2YBa9lPqaSI69OKSzCbKOgCHQcYtHyByAwAnUMMtCzvHVF3Un_-vXJGAg0CqENkY/s937/Captura%20de%20pantalla%202026-06-17%20135143.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="434" data-original-width="937" height="296" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgrUFN9uq9pyOroMKqlgUT35ZRluUbYQBO0kIT5U95K9LlNeCbEsEuov5v0XQlLj29_JK6SwlFZc5_OZGUq1SIRbFS9FNX7sfxOD1gJ4EoJO1blJXONp-I5IqC3sMy2YBa9lPqaSI69OKSzCbKOgCHQcYtHyByAwAnUMMtCzvHVF3Un_-vXJGAg0CqENkY/w640-h296/Captura%20de%20pantalla%202026-06-17%20135143.png" width="640" /></a></div><br /><div>Y listo nos muestra el mensaje de archivo extraído, ahora si queremos agregar solo damos clic en el botón agregar y aparecerá un cuadro de diálogo y elegimos el archivo a agregar este.</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh51ldpdpkoXqqiCgeaFnjzBk7SR-4i2m8_ln63wAI4fZNwAMA7uISsTXiCc1FDH04oUMgWpS6dJw53myAFO5fySJcuzkc9ykbxCuMQFngasNH159er608LGWuEHkUV2KPTnEBDUt9tFGNfSFdscYsLmg8OCI6NZQzLZJTZdgg4nu9Zuo9wVD5f7HU7L5o/s639/Captura%20de%20pantalla%202026-06-17%20135535.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="353" data-original-width="639" height="354" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh51ldpdpkoXqqiCgeaFnjzBk7SR-4i2m8_ln63wAI4fZNwAMA7uISsTXiCc1FDH04oUMgWpS6dJw53myAFO5fySJcuzkc9ykbxCuMQFngasNH159er608LGWuEHkUV2KPTnEBDUt9tFGNfSFdscYsLmg8OCI6NZQzLZJTZdgg4nu9Zuo9wVD5f7HU7L5o/w640-h354/Captura%20de%20pantalla%202026-06-17%20135535.png" width="640" /></a></div><br /><div><br /></div><div>Yo elegí el archivo de firefox.exe y nos manda el siguiente mensaje</div><div><br /></div><div class="separator" style="clear: both; text-align: left;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBVdQP3ESY8mtP7-4ehI0Y89EWGXWovYK1PHXxfb3IPboNe4i-E5ybmPI38rXQj2r0VfZ8IbFY7ThNafbW3LMF4kKjobwKxrVcAn97U-LUW4Q4l7bj8Ud-pCQIID0sO7tJCElNlfrQTLS2rPL6w9NvkWmzFsxg3EH_NZCW4s7OdypFFIhIOza9hM0tgsU/s748/Captura%20de%20pantalla%202026-06-17%20135648.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="581" data-original-width="748" height="498" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBVdQP3ESY8mtP7-4ehI0Y89EWGXWovYK1PHXxfb3IPboNe4i-E5ybmPI38rXQj2r0VfZ8IbFY7ThNafbW3LMF4kKjobwKxrVcAn97U-LUW4Q4l7bj8Ud-pCQIID0sO7tJCElNlfrQTLS2rPL6w9NvkWmzFsxg3EH_NZCW4s7OdypFFIhIOza9hM0tgsU/w640-h498/Captura%20de%20pantalla%202026-06-17%20135648.png" width="640" /></a>después otro mensaje que dice que elijamos de nuevo el archivo rar, ya que el valor del examinar cambio</div></div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEikKNhyphenhyphenRm6pQ7-UY8hG0DPUCjQM5sYRgQ-C7rGRja3hNq-QRKwv0lekQ1cTVxM5A2b8c9RcqZ62ymSF6nf9MrBUEwiaI9BUM-8vOMl-7c6lbjyrVPBe6Ai0Sa0SI4SS0IY-JPfbp1b1oJ8Qwc5rf1pLR1aGRm75F1-iSewSnugLog72MApCL9LUIqOXtGs/s284/Captura%20de%20pantalla%202026-06-17%20135749.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="209" data-original-width="284" height="209" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEikKNhyphenhyphenRm6pQ7-UY8hG0DPUCjQM5sYRgQ-C7rGRja3hNq-QRKwv0lekQ1cTVxM5A2b8c9RcqZ62ymSF6nf9MrBUEwiaI9BUM-8vOMl-7c6lbjyrVPBe6Ai0Sa0SI4SS0IY-JPfbp1b1oJ8Qwc5rf1pLR1aGRm75F1-iSewSnugLog72MApCL9LUIqOXtGs/s1600/Captura%20de%20pantalla%202026-06-17%20135749.png" width="284" /></a></div><br /><div>Ahora damos clic en examinar y elegimos el archivo rar de nuevo y damos clic en el botón examinar y vemos que nos muestra que el archivo si se agregó</div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjP52zbw4R-_SAaeSTd7CnISgBXfBltAAOfXURYcSAq-OG7x4xzhPJqc8J6FowDC-ELcMSpHDS8NWxEwXyr-T9NCZ9hun23a0x_4a7i6rjoc-ZuPgxF7a_degeK2HLcGcWjVgKRuflZqqei3kweyN0z3zVxA-Dcg9twBh_BTLBFOfwSD9MbqHDQfaaAl5A/s773/Captura%20de%20pantalla%202026-06-17%20140016.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="582" data-original-width="773" height="482" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjP52zbw4R-_SAaeSTd7CnISgBXfBltAAOfXURYcSAq-OG7x4xzhPJqc8J6FowDC-ELcMSpHDS8NWxEwXyr-T9NCZ9hun23a0x_4a7i6rjoc-ZuPgxF7a_degeK2HLcGcWjVgKRuflZqqei3kweyN0z3zVxA-Dcg9twBh_BTLBFOfwSD9MbqHDQfaaAl5A/w640-h482/Captura%20de%20pantalla%202026-06-17%20140016.png" width="640" /></a></div>Ahora si queremos eliminar el archivo damos clic en el botón que dice eso, pero antes copeamos el nombre del archivo y pegamos en el cuadro de texto que aparecerá como se ve en la imagen<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXouTyj1ya_ezpGO7gWk3b70XkxTplJw1-2HCnagEkl9iC9i04WvTgYE09zKj1jJizaq9UJwd3ZWt_mIsY882_90QSlJPIFHJmKTHw1tmDEdbt3_2ozXwxe3xul8e6cIio7OY15sTTBuWS_K3ai6zKeBHz98NHSAyjr59ViR7kkF7x9FTmyd3cC5_qh6U/s701/Captura%20de%20pantalla%202026-06-17%20140123.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="605" data-original-width="701" height="552" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXouTyj1ya_ezpGO7gWk3b70XkxTplJw1-2HCnagEkl9iC9i04WvTgYE09zKj1jJizaq9UJwd3ZWt_mIsY882_90QSlJPIFHJmKTHw1tmDEdbt3_2ozXwxe3xul8e6cIio7OY15sTTBuWS_K3ai6zKeBHz98NHSAyjr59ViR7kkF7x9FTmyd3cC5_qh6U/w640-h552/Captura%20de%20pantalla%202026-06-17%20140123.png" width="640" /></a></div>Y nos muestra lo siguiente<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiD88Ew78iIhzPhkA8xO74HaMouptyGStZVzsZD5QcqYUr_5ZD27YvhuVm5dKqlg_-IojKqIRttfy5Attpm9bO5inAt3O4xj9FrSZrdQy4qLMIrcvQkPWn5Y8nYQlC3BiecTGxq1qWzbH55LfumUgobrEUIY8hlouOKDfYpAiJyFZDv-lo1VwXgTk3AdvE/s418/Captura%20de%20pantalla%202026-06-17%20140312.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="306" data-original-width="418" height="293" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiD88Ew78iIhzPhkA8xO74HaMouptyGStZVzsZD5QcqYUr_5ZD27YvhuVm5dKqlg_-IojKqIRttfy5Attpm9bO5inAt3O4xj9FrSZrdQy4qLMIrcvQkPWn5Y8nYQlC3BiecTGxq1qWzbH55LfumUgobrEUIY8hlouOKDfYpAiJyFZDv-lo1VwXgTk3AdvE/w400-h293/Captura%20de%20pantalla%202026-06-17%20140312.png" width="400" /></a></div><br /><div>Bueno ahora les dejaré el código</div><div><br /></div><div>


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Simple Analizador De Archivos Rar&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;input type="file" size="50" id="archi"&gt;&lt;br&gt;&lt;br&gt;
&lt;textarea cols="100" rows="30" id="log" disabled&gt;&lt;/textarea&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Ver Archivos" id="v" onclick="ver()"&gt;
&lt;input type="button" value="Extraer" id="ex" onclick="extrae()" disabled&gt;
&lt;input type="button" value="Extraer Todo" id="tod" onclick="todo()" disabled&gt;
&lt;input type="button" value="Agregar" id="agre" onclick="agregar()" disabled&gt;
&lt;input type="button" value="Eliminar" id="del" onclick="dele()" disabled&gt;

&lt;/center&gt;
&lt;script&gt;
var shell=new ActiveXObject("WScript.Shell");
var fso=new ActiveXObject("Scripting.FileSystemObject");
var res,loger,f,posi;
function ver()
{
    f = document.getElementById("archi").value;
	
   if(fso.FileExists(f) &amp;&amp; /\.rar$/i.test(f))
   {
      loger=shell.Exec("C:\\Program Files\\WinRAR\\unrar.exe l " + String.fromCharCode(34) + f + String.fromCharCode(34));
      res=loger.StdOut.ReadAll();
      posi=res.indexOf("Atributos");
      res=res.substr(posi);
	   
      document.getElementById("log").value=res;
      document.getElementById("ex").disabled=false;
      document.getElementById("tod").disabled=false;
      document.getElementById("agre").disabled=false;
      document.getElementById("del").disabled=false;
   }
   else
   {
       alert("Error El Archivo No Existe...");
   } 	
}
function extrae()
{
   var file=window.prompt("Dame El Nombre Del Archivo a Extraer");
   
   f = document.getElementById("archi").value;
   loger=shell.Exec("C:\\Program Files\\WinRAR\\unrar.exe x " + String.fromCharCode(34) + f + String.fromCharCode(34) + " " + String.fromCharCode(34) + file + String.fromCharCode(34));
   //res=loger.StdOut.ReadAll();
   alert("Archivo Extraido Con Exito...");
}
function todo()
{
   
   f = document.getElementById("archi").value;
   posi=f.lastIndexOf("\\");
   res=f.substr(0,posi);
   loger=shell.Exec("C:\\Program Files\\WinRAR\\unrar.exe x " + String.fromCharCode(34) + f + String.fromCharCode(34) + " " + String.fromCharCode(34) + res + String.fromCharCode(34));
   //res=loger.StdOut.ReadAll();
   alert("Archivos Extraidos Con Exito...");
}
function agregar()
{
    f = document.getElementById("archi").value;
    document.getElementById("archi").click();
    res=document.getElementById("archi").value;
    	
    loger=shell.Exec("C:\\Program Files\\WinRAR\\rar.exe a -ep " + String.fromCharCode(34) + f + String.fromCharCode(34) + " " + String.fromCharCode(34) + res + String.fromCharCode(34));
    res=loger.StdOut.ReadAll();
    alert(res);
    document.getElementById("ex").disabled=true;
    document.getElementById("tod").disabled=true;
    document.getElementById("agre").disabled=true;
    document.getElementById("del").disabled=true;
    alert("Ahora Elige El Archivo rar");
}
function dele()
{
   var file=window.prompt("Dame El Nombre Del Archivo a Extraer");
   
   f = document.getElementById("archi").value;
   loger=shell.Exec("C:\\Program Files\\WinRAR\\rar.exe d " + String.fromCharCode(34) + f + String.fromCharCode(34) + " " + String.fromCharCode(34) + file + String.fromCharCode(34));
   res=loger.StdOut.ReadAll();
   alert(res);
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>




</div><div><br /></div><div>Aclaro el código se puede mejorar yo lo hice de manera simple y pose algún comentario porque se trababa, ya que usaba&nbsp;<span style="color: red;">StdOut.ReadAll()</span>&nbsp; en fin ahora les muestro el codigo de la IA una foto primero</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjfX_OfBREidprX753onHSe6-wW6dItaQfc63rNDs6_q2ln_8t_b5BJEfAwg_qgw-HZPWic0gPwTBhSYa0HLYHPYDsfB9R5vEN7i7KBtYzvl_NoEYO3YxeqTPbqas2SQHkOFWqGs4EL9AsiPE04O2gCjzdjPXg6bELfKiyODJiIoc1S-u1U2znBrELyUt0/s1126/Captura%20de%20pantalla%202026-06-17%20141440.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="435" data-original-width="1126" height="248" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjfX_OfBREidprX753onHSe6-wW6dItaQfc63rNDs6_q2ln_8t_b5BJEfAwg_qgw-HZPWic0gPwTBhSYa0HLYHPYDsfB9R5vEN7i7KBtYzvl_NoEYO3YxeqTPbqas2SQHkOFWqGs4EL9AsiPE04O2gCjzdjPXg6bELfKiyODJiIoc1S-u1U2znBrELyUt0/w640-h248/Captura%20de%20pantalla%202026-06-17%20141440.png" width="640" /></a></div><br /><div><br /><div>Como ven tiene mejor presentación que el mío y es más complejo... Aclaro si me gusta como quedo la versión del IA, pero ami en lo personal me gusta lo más simple para practicar y enseñar en fin, si quieren probarlo damos clic en buscar y elegimos el archivo rar y después damos clic en ver contenido.... Ahora su código</div><div><br /></div><div>
  
  
  
<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;!DOCTYPE html&gt;
&lt;html&gt;
&lt;head&gt;
&lt;meta http-equiv="Content-Type" content="text/html; charset=utf-8"&gt;
&lt;title&gt;Visor de Archivos RAR&lt;/title&gt;
&lt;HTA:APPLICATION
    ID="VisorRAR"
    APPLICATIONNAME="VisorRAR"
    BORDER="thin"
    CAPTION="yes"
    ICON="shell32.dll,21"
    MAXIMIZEBUTTON="yes"
    MINIMIZEBUTTON="yes"
    SCROLL="auto"
    SINGLEINSTANCE="yes"
    SYSMENU="yes"
    WINDOWSTATE="normal"
/&gt;
&lt;style&gt;
  html, body {
    height: 100%;
    margin: 0;
    font-family: "Segoe UI", Tahoma, Arial, sans-serif;
    background: #1e1e1e;
    color: #e0e0e0;
  }
  .barra {
    padding: 12px;
    background: #2d2d30;
    border-bottom: 1px solid #444;
  }
  #ruta {
    width: 55%;
    padding: 5px;
    background: #1e1e1e;
    color: #fff;
    border: 1px solid #555;
  }
  button {
    padding: 5px 14px;
    margin-left: 6px;
    background: #3c3c3c;
    color: #fff;
    border: 1px solid #555;
    cursor: pointer;
  }
  button:hover { background: #505050; }
  #salida {
    margin: 12px;
    height: 75%;
    overflow: auto;
    background: #0c0c0c;
    color: #6fdc6f;
    font-family: Consolas, "Courier New", monospace;
    font-size: 13px;
    padding: 10px;
    white-space: pre;
    border: 1px solid #333;
  }
  #estado {
    margin-left: 12px;
    font-size: 12px;
    color: #999;
  }
  #herramienta {
    margin-top: 6px;
    font-size: 11px;
    color: #888;
  }
&lt;/style&gt;
&lt;/head&gt;
&lt;body onload="document.getElementById('herramienta').innerText = mostrarHerramienta();"&gt;

&lt;div class="barra"&gt;
  &lt;input type="text" id="ruta" placeholder="Ruta completa del archivo .rar"&gt;
  &lt;input type="file" id="explorador" accept=".rar" style="display:none"
         onchange="document.getElementById('ruta').value = this.value;"&gt;
  &lt;button onclick="document.getElementById('explorador').click();"&gt;Buscar...&lt;/button&gt;
  &lt;button onclick="listarContenido();"&gt;Ver contenido&lt;/button&gt;
  &lt;span id="estado"&gt;&lt;/span&gt;
  &lt;div id="herramienta"&gt;&lt;/div&gt;
&lt;/div&gt;

&lt;div id="salida"&gt;El contenido del archivo .rar aparecerá aquí...&lt;/div&gt;

&lt;script language="JScript"&gt;

// Busca 7-Zip o WinRAR en las rutas habituales de instalación
function buscarHerramienta() {
  var fso = new ActiveXObject("Scripting.FileSystemObject");
  var candidatos = [
    {ruta: "C:\\Program Files\\7-Zip\\7z.exe", tipo: "7z"},
    {ruta: "C:\\Program Files (x86)\\7-Zip\\7z.exe", tipo: "7z"},
    {ruta: "C:\\Program Files\\WinRAR\\UnRAR.exe", tipo: "unrar"},
    {ruta: "C:\\Program Files (x86)\\WinRAR\\UnRAR.exe", tipo: "unrar"},
    {ruta: "C:\\Program Files\\WinRAR\\Rar.exe", tipo: "unrar"},
    {ruta: "C:\\Program Files (x86)\\WinRAR\\Rar.exe", tipo: "unrar"}
  ];
  for (var i = 0; i &lt; candidatos.length; i++) {
    if (fso.FileExists(candidatos[i].ruta)) return candidatos[i];
  }
  return null;
}

function mostrarHerramienta() {
  var h = buscarHerramienta();
  if (h) {
    return "Herramienta detectada: " + h.ruta;
  }
  return "No se detectó 7-Zip ni WinRAR. Instala alguno de los dos para poder listar archivos .rar.";
}

function listarContenido() {
  var rutaArchivo = document.getElementById("ruta").value;
  var salida = document.getElementById("salida");
  var estado = document.getElementById("estado");

  if (!rutaArchivo) {
    alert("Escribe o selecciona la ruta de un archivo .rar");
    return;
  }

  var fso = new ActiveXObject("Scripting.FileSystemObject");
  if (!fso.FileExists(rutaArchivo)) {
    alert("El archivo no existe:\n" + rutaArchivo);
    return;
  }

  var herramienta = buscarHerramienta();
  if (!herramienta) {
    salida.innerText = "No se encontró ninguna herramienta capaz de leer archivos RAR.\n\n" +
      "Instala 7-Zip (https://www.7-zip.org) o WinRAR y vuelve a intentarlo.";
    return;
  }

  estado.innerText = "Leyendo...";
  salida.innerText = "";

  var comando;
  if (herramienta.tipo === "7z") {
    // 7z l = listar contenido en formato de tabla
    comando = '"' + herramienta.ruta + '" l "' + rutaArchivo + '"';
  } else {
    // UnRAR/Rar lb = listar solo nombres de archivo (bare list)
    comando = '"' + herramienta.ruta + '" lb "' + rutaArchivo + '"';
  }

  var shell = new ActiveXObject("WScript.Shell");
  try {
    var proceso = shell.Exec(comando);
    var resultado = proceso.StdOut.ReadAll();
    var errores = proceso.StdErr.ReadAll();

    if (resultado.replace(/\s/g, "") === "" &amp;&amp; errores.replace(/\s/g, "") !== "") {
      salida.innerText = "Error al leer el archivo:\n\n" + errores;
    } else {
      salida.innerText = resultado;
    }
  } catch (e) {
    salida.innerText = "Ocurrió un error al ejecutar el comando:\n" + e.message;
  } finally {
    estado.innerText = "";
  }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>
  
  
  
  
  
  
  
  
  
  
  
  <br /><div><br /><div>ahora una foto de lo que nos muestra</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMVahLv56_YBbzUJBt-TfQNzzAhAvJ7uRQM4qTHKM0UExs4ILPFjMdMJJPeTPYBipnCxfRo9MLXfrZsLpzY_9sM3u5spsBRnJIgO_Kk2YRsdnRXho12ZpvSLiWefRAuZYKIuhaxaxdSQpEJPuxiSu2OAEdd8IGUbKFFgni_qFajvhxonHIQrgt_q0Depg/s1080/Captura%20de%20pantalla%202026-06-17%20142047.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="286" data-original-width="1080" height="170" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMVahLv56_YBbzUJBt-TfQNzzAhAvJ7uRQM4qTHKM0UExs4ILPFjMdMJJPeTPYBipnCxfRo9MLXfrZsLpzY_9sM3u5spsBRnJIgO_Kk2YRsdnRXho12ZpvSLiWefRAuZYKIuhaxaxdSQpEJPuxiSu2OAEdd8IGUbKFFgni_qFajvhxonHIQrgt_q0Depg/w640-h170/Captura%20de%20pantalla%202026-06-17%20142047.png" width="640" /></a></div><br /><div><br /></div><div><div>Bueno si quiere probar los código solo copean y pegan en el bloc de notas y aguardan como "visor.hta"</div><div><br /></div><div>bueno creo que eso es todo saludos Flamer</div></div><div><br /></div><div><br /></div></div></div></div>