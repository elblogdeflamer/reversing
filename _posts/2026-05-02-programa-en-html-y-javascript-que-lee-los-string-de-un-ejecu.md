---
layout: post
title: "Programa En Html y JavaScript Que Lee Los String De Un Ejecutable"
date: 2026-05-02
---

<p>Hola amigos hoy les dejaré un simple programa que muestra los String de un ejecutable, no lo he probado con imágenes u otros archivos pero debe de funcionar.</p><p>Nota: no lee Unicode así que no esperen todos los String</p><p>aquí una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg6FOot9N29nmAKp8jJ7zK9zzDdvh79n5vrn4P2HuI0l7QyBIXADpBTGGzuCwQiMrO1GvFlP6D3GroVQq932Gwk-8yCvOvDI_L4mud2vzy6tkq9q07K_pZaHXW2ioOoKu4bslU_8IRe4kgWSsyhrVJyRTKZ21YtlWVY7_RZ301JHuBKVM5rvLplsObtEcg/s856/Captura%20de%20pantalla%202026-05-02%20150725.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="650" data-original-width="856" height="304" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg6FOot9N29nmAKp8jJ7zK9zzDdvh79n5vrn4P2HuI0l7QyBIXADpBTGGzuCwQiMrO1GvFlP6D3GroVQq932Gwk-8yCvOvDI_L4mud2vzy6tkq9q07K_pZaHXW2ioOoKu4bslU_8IRe4kgWSsyhrVJyRTKZ21YtlWVY7_RZ301JHuBKVM5rvLplsObtEcg/w400-h304/Captura%20de%20pantalla%202026-05-02%20150725.png" width="400" /></a></div><br /><p>Ahora lo probaremos con el crackme 12 de&nbsp;ShoulcK y me muestra lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjY0XcWbUemPiDUN4r-GAWZaICfP0SUISodBFq4LYBLRiwW7q-JaQ0OJCoHmBuavnJxfqocsfPAfIR_87vqm82LUsKXQ3gmx8iSk2wwrMCM4fBHSi7yONOTNVLS1IIFC3s1ncDihgNgctewt5ygTvh8jCXRMvCxf0cE-nsSD1MaVHWfaKsO8pr9UllTdiA/s842/Captura%20de%20pantalla%202026-05-02%20150932.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="583" data-original-width="842" height="278" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjY0XcWbUemPiDUN4r-GAWZaICfP0SUISodBFq4LYBLRiwW7q-JaQ0OJCoHmBuavnJxfqocsfPAfIR_87vqm82LUsKXQ3gmx8iSk2wwrMCM4fBHSi7yONOTNVLS1IIFC3s1ncDihgNgctewt5ygTvh8jCXRMvCxf0cE-nsSD1MaVHWfaKsO8pr9UllTdiA/w400-h278/Captura%20de%20pantalla%202026-05-02%20150932.png" width="400" /></a></div><br /><p>Bueno aquí les dejó el código, si lo quieren probar solo copean y pegan en el bloc de notas y aguardan como extractor.hta por otro lado estoy en el crackme 6 de Rogerfm así que creo que será el siguiente tema y después veré este crackme u otro</p><p>
  
  
</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Extractor de Strings&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;center&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="file" id="ruta" size="50"&gt;&lt;br&gt;&lt;br&gt;
&lt;button onclick="extraer()"&gt;Extraer Strings&lt;/button&gt;
&lt;br&gt;&lt;br&gt;
&lt;textarea id="log" cols="80" rows="25"&gt;&lt;/textarea&gt;
&lt;/center&gt;
&lt;script&gt;
function extraer()
{
    var fso = new ActiveXObject("Scripting.FileSystemObject");
    var archivo = fso.OpenTextFile(document.getElementById("ruta").value, 1, false);

    var contenido = archivo.ReadAll();
    archivo.Close();

    var resultado = "";
    var actual = "";

    for (var i = 0; i &lt; contenido.length; i++)
    {
        var c = contenido.charCodeAt(i);

        // rango ASCII imprimible
        if (c &gt;= 32 &amp;&amp; c &lt;= 126)
        {
            actual += String.fromCharCode(c);
        }
        else
        {
            if (actual.length &gt;= 4) // mínimo tamaño
            {
                resultado += actual + "\n";
            }
            actual = "";
        }
    }
    document.getElementById("log").value = resultado;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>  
  
  
  
  
  
  &nbsp;<p></p><p>Bueno creo que eso es todo espero les guste, ya lo prevé con un archivo ZIP asiendo este escrito lo intente y medio lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBC4mPrl6iPYpK8yIoXGLWm_NNT138NgWshOM7CvrvlcaaQ-v6jDr8K4ynMm_OZAr7uMap4YkmtU2RhYGW1vvP4AR9PUGgMQSxMoaytf1DrtASE7wszwPX1cJBq4IGqdxjXcaRMNdKVsPPSHllmlBxmDdFkPhyphenhyphenOhnpA5_xs41YW4R4rAX6Xg6N5ezYhqY/s883/Captura%20de%20pantalla%202026-05-02%20152304.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="631" data-original-width="883" height="286" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBC4mPrl6iPYpK8yIoXGLWm_NNT138NgWshOM7CvrvlcaaQ-v6jDr8K4ynMm_OZAr7uMap4YkmtU2RhYGW1vvP4AR9PUGgMQSxMoaytf1DrtASE7wszwPX1cJBq4IGqdxjXcaRMNdKVsPPSHllmlBxmDdFkPhyphenhyphenOhnpA5_xs41YW4R4rAX6Xg6N5ezYhqY/w400-h286/Captura%20de%20pantalla%202026-05-02%20152304.png" width="400" /></a></div><p>Resulta que al final del texto me muestra los archivos en listados del archivo ZIP bueno, saludos Flamer y espero les sirva a alguien</p><p>&nbsp;</p>