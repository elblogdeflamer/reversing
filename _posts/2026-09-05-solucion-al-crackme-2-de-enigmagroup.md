---
layout: post
title: "Solucion al Crackme 2 De Enigmagroup"
date: 2026-09-05
---

<p>Hola amigos hoy veremos la solución del crackme 2 de la página Enigmagroup, vamos a ver si los resolvemos todos los retos, me pondré a resolverlos y a presentar sus soluciones, ya que la página desapareció por completo y el dominio está ocupado por otras personas y por otra parte su creador Chris o mejor llamado Psychomarine murió hace ya 3 años y nos dejó estos crackmes como su legado, bueno empecemos.</p><p>Este es el reto y al poner el mause en el botón Submit se desactiva y al ponerlo en cancelar se vuelve a activar pero esto no nos deja hacerle clic aquí una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjJDzYRAoIx7dktLiUpefpT_SJ8VLBkZzgMYstAERd6detKuLUph7TI-H5doA-oES3PX1BdgTRf0cYPcBa4zgellkKWkWuwV7eLs1mKn6j0FyfwQVo6AYmAn_GyiVSyWKUn80hUrIgHFe3uibT-S0fTI7RFuTXCnHocLr6I3pRPirjfMRKHVf925FiHEQ4/s266/Captura%20de%20pantalla%202026-09-05%20145934.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="188" data-original-width="266" height="188" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjJDzYRAoIx7dktLiUpefpT_SJ8VLBkZzgMYstAERd6detKuLUph7TI-H5doA-oES3PX1BdgTRf0cYPcBa4zgellkKWkWuwV7eLs1mKn6j0FyfwQVo6AYmAn_GyiVSyWKUn80hUrIgHFe3uibT-S0fTI7RFuTXCnHocLr6I3pRPirjfMRKHVf925FiHEQ4/s1600/Captura%20de%20pantalla%202026-09-05%20145934.png" width="266" /></a></div><br /><p>Lo abrimos con el x32dbg y le ponemos esto en el CommandBar o barra de comandos "bp EnableWindow"</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjVjkdybBXqRUC_gPGu0EPRKXEilQC0_JDLe7FE9SPzgJj5Ht2NZ_ipVklbdn4_MyOBwSALha9JA14JmKX3HGegiCCwzOHuo9-pfB2K_OFba-yNaKUXhg-de4BkCs5YKBSDVQI8OX7rsKntCy4Ji3o0GyAyR7Kb-NQJMh02DI7GJpRGqDbV-hPoqjydhCM/s251/Captura%20de%20pantalla%202026-09-05%20150155.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="96" data-original-width="251" height="96" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjVjkdybBXqRUC_gPGu0EPRKXEilQC0_JDLe7FE9SPzgJj5Ht2NZ_ipVklbdn4_MyOBwSALha9JA14JmKX3HGegiCCwzOHuo9-pfB2K_OFba-yNaKUXhg-de4BkCs5YKBSDVQI8OX7rsKntCy4Ji3o0GyAyR7Kb-NQJMh02DI7GJpRGqDbV-hPoqjydhCM/s1600/Captura%20de%20pantalla%202026-09-05%20150155.png" width="251" /></a></div><br /><p>Y presionamos enter ahora se detendrá en la API que desactiva el botón y activa..., ya que se detenga solo nos vamos presionando F8 y hasta llegar de nuevo desamblado del crackme,&nbsp; para que no se pierdan tienen que llegar al CALL que activa el botón, lo aclaro porque está otro CALL que en este no se pueden hacer nada y como pusimos un breackpoint en la API se detendrá así que si llegan a esa zona no hagan nada no tiene caso, buscamos otro CALL no ese</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGGG8nP-iI0hs5iqjCxlB3JT4ZV0dnQlxm2T2eGM6yv2e6NqAdwl2CxL9ik_xv7JSnMgCs98_dkqgP4rbdx-dfA3SveU4yR7YwMHBMKWKHqfv7fDk02lc7GacDImlN4g0Qx_SGUPrsjsn-1ILipgxLuAgj-rZd9dPnCZ3l5RKw-unTS7vqTtLW2H5XCwA/s1018/Captura%20de%20pantalla%202026-09-05%20150713.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="597" data-original-width="1018" height="188" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGGG8nP-iI0hs5iqjCxlB3JT4ZV0dnQlxm2T2eGM6yv2e6NqAdwl2CxL9ik_xv7JSnMgCs98_dkqgP4rbdx-dfA3SveU4yR7YwMHBMKWKHqfv7fDk02lc7GacDImlN4g0Qx_SGUPrsjsn-1ILipgxLuAgj-rZd9dPnCZ3l5RKw-unTS7vqTtLW2H5XCwA/s320/Captura%20de%20pantalla%202026-09-05%20150713.png" width="320" /></a></div><br /><p>Solo al ejecutarlo si se detiene en la API Enablewindow déjenlo correr y pongan el ratón en el botón submit y se detendrá eso los mandara al CALL correcto que es este el de la dirección 004036D2</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjiyfEQu61k2yCZkOWUCo_k5C2_KZ7PoctLm0vu88hKg8h_jl18D9V8_OiXD4wDDAGd_gBDl4JETLc_zcRgMPVCWlT8KMQk0dX89zAvSmdiFWMMnDoQFPurlcJ18CnCCHbSiKyX85z8iNNdmMGsYLRpjMQpXYavgF2mqWuWRlCwhT9062m1lhAROflBjts/s1436/Captura%20de%20pantalla%202026-09-05%20151256.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="651" data-original-width="1436" height="290" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjiyfEQu61k2yCZkOWUCo_k5C2_KZ7PoctLm0vu88hKg8h_jl18D9V8_OiXD4wDDAGd_gBDl4JETLc_zcRgMPVCWlT8KMQk0dX89zAvSmdiFWMMnDoQFPurlcJ18CnCCHbSiKyX85z8iNNdmMGsYLRpjMQpXYavgF2mqWuWRlCwhT9062m1lhAROflBjts/w640-h290/Captura%20de%20pantalla%202026-09-05%20151256.png" width="640" /></a></div><br /><p>Vemos que el registro EBX está en 1 así que modificaremos la línea&nbsp;</p><p>004036CE | 57&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;| push edi&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;&nbsp;</p><p>por&nbsp;</p><p>004036CE | 53&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;| push ebx&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;</p><p>Y guardamos los cambios y llamamos al nuevo archivo "App2_Activado.exe" y vemos que el nuevo archivo no se desactiva el botón... Bueno ahora pasamos a encontrar el serial, así que ponemos un breakpoint en la dirección</p><p>00403209 | FF15 54104000&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; | call dword ptr ds:[&lt;__vbaVarTstEq&gt;]&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; |</p><p>Y ejecutamos y ponemos como contraseña "123456" y&nbsp; nos vamos traseando con F7 ese CALL y vemos que compara el serial ingresado con "TOPGUN"</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgaLmQRAnVkU2-Wr0yR05KtItXOjokyWo7Z9tlpXsrnvOrp-u1g0Db9h-U_Dycd50FYK5uu8909qN6G4NVrQjz4DJLsItDYTXBvFeEDci8_2vqXVOXq2AV-mEP0d5s8Imbm5G8qmXuTbx6PE2K8SdVAdP-eg_SE72863z3dM0xtC9dkJ1P1PFkwvBWz9ZU/s1083/Captura%20de%20pantalla%202026-09-05%20152149.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="252" data-original-width="1083" height="148" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgaLmQRAnVkU2-Wr0yR05KtItXOjokyWo7Z9tlpXsrnvOrp-u1g0Db9h-U_Dycd50FYK5uu8909qN6G4NVrQjz4DJLsItDYTXBvFeEDci8_2vqXVOXq2AV-mEP0d5s8Imbm5G8qmXuTbx6PE2K8SdVAdP-eg_SE72863z3dM0xtC9dkJ1P1PFkwvBWz9ZU/w640-h148/Captura%20de%20pantalla%202026-09-05%20152149.png" width="640" /></a></div><br /><p>Asi que ingresamos ese serial como nombre para ver que nos arroja y como vemos nos arroja el cartelito correcto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfz66Z_zhGWfagog5BwEqFkLgxgkyZhk-xaOEVP27Uepb8q2cdlg0w-4mxE5zpBLT7lHqt6fcSpFbGoQyZScZgR8B2mDNC3DeJjwc6wEqvujpy3XvzTSFKw4127jPz_EYYCAXl8zMxm-f0i_WMHYXQoTo0ARgYbXd_otQW9HJKME9k2oWNcmR1yFat8Pg/s278/Captura%20de%20pantalla%202026-09-05%20152318.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="200" data-original-width="278" height="200" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgfz66Z_zhGWfagog5BwEqFkLgxgkyZhk-xaOEVP27Uepb8q2cdlg0w-4mxE5zpBLT7lHqt6fcSpFbGoQyZScZgR8B2mDNC3DeJjwc6wEqvujpy3XvzTSFKw4127jPz_EYYCAXl8zMxm-f0i_WMHYXQoTo0ARgYbXd_otQW9HJKME9k2oWNcmR1yFat8Pg/s1600/Captura%20de%20pantalla%202026-09-05%20152318.png" width="278" /></a></div><br /><p>Bueno les dejaré un código en JavaScript para activar el botón, solo funciona con este crackme no con otros</p><p>





</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Activar Boton&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;br&gt;&lt;br&gt;
&lt;center&gt;
&lt;input type="file" id="archivo"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button" value="Activar" onclick="activa()"&gt;
&lt;/center&gt;
&lt;script&gt;
async function activa()
{
    // Obtener el objeto File
    const input = document.getElementById("archivo");
    const archivo = input.files[0];

    if (!archivo)
    {
        alert("Selecciona un archivo");
        return;
    }

    // Leer archivo como ArrayBuffer
    const buffer = await archivo.arrayBuffer();

    // Convertirlo a Uint8Array
    const datos = new Uint8Array(buffer);

    // Comprobar que exista la posición
    if (datos.length &lt;= 14030)
    {
        alert("El archivo es demasiado pequeño");
        return;
    }

    // Mostrar byte original
    alert("Original: 0x" + datos[14030].toString(16).padStart(2, "0"));

    // Modificar byte
    datos[14030] = 0x53;

    // Mostrar nuevo byte
    alert("Nuevo: 0x" + datos[14030].toString(16).padStart(2, "0"));

    // Crear archivo modificado
    const nuevoArchivo = new Blob([datos], {
        type: "application/octet-stream"
    });

    // Descargar
    const enlace = document.createElement("a");

    enlace.href = URL.createObjectURL(nuevoArchivo);
    enlace.download = "App2_Activado.exe";

    enlace.click();

    // Liberar URL
    URL.revokeObjectURL(enlace.href);
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>







<p></p><p>Aqui una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjWB5lqTvkQ4-hEqz-bR0ZP25c7hGo-CdYRYpGkRbUhSceaUvNLfg-Jx7y7HDbukt40HNArgfNIonlBFwbtC4zJZgX0KrqI5nQhpgYtGdM3hAVTBIISid_7VqirwrHyq1X-UzKcODouV3dmmi6zrEp-G9tt4O8Cr1zGOQHVTEZjIlmI-kmFDBN0h66PR_8/s516/Captura%20de%20pantalla%202026-09-05%20152601.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="192" data-original-width="516" height="119" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjWB5lqTvkQ4-hEqz-bR0ZP25c7hGo-CdYRYpGkRbUhSceaUvNLfg-Jx7y7HDbukt40HNArgfNIonlBFwbtC4zJZgX0KrqI5nQhpgYtGdM3hAVTBIISid_7VqirwrHyq1X-UzKcODouV3dmmi6zrEp-G9tt4O8Cr1zGOQHVTEZjIlmI-kmFDBN0h66PR_8/s320/Captura%20de%20pantalla%202026-09-05%20152601.png" width="320" /></a></div><br /><p>Si les aparece este cartelito al ejecutar el nuevo archivo descargado</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQdTsVosjXX1iLf2ipFS20_zM8L4sGfn4WnxXaUmw3olLbItN2tnJmQhHP160mOvprvlDs6oyQfKm8UfdpvO0Lz1k5NHmud1fYMzhGoOg7mh5BljxlSVddlMTVKa2fErqnFrIGjr8fitCwNHo3q7q1vyT_i7evkjMMLSTGmst5rUyo4Iin_-GOycu_QPc/s374/Captura%20de%20pantalla%202026-09-05%20152659.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="226" data-original-width="374" height="193" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQdTsVosjXX1iLf2ipFS20_zM8L4sGfn4WnxXaUmw3olLbItN2tnJmQhHP160mOvprvlDs6oyQfKm8UfdpvO0Lz1k5NHmud1fYMzhGoOg7mh5BljxlSVddlMTVKa2fErqnFrIGjr8fitCwNHo3q7q1vyT_i7evkjMMLSTGmst5rUyo4Iin_-GOycu_QPc/s320/Captura%20de%20pantalla%202026-09-05%20152659.png" width="320" /></a></div><br /><p>Solo ceban a propiedades y palomean la opción desbloquear y aplicar cambios...Nota: esto solo es para el reto este no para otros archivos que desconoscan, ya que podrían correr peligro</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj2IhBMRYmXJPhKa-VZ5N9vPceDfCsbi1VDPMVKJTiyc75MQYVzf9rR_p-Mb0vR6K75N9SN1H-BfOHXWahOKswZXW3C1S51FcDsRVZzsvHEEPSkF6_IhjPAb6gYeDPUG5noz4ak_jk91-x57lP5PT8tHPguZ-k1479-XnOz8xHilBKXss8nWU0Xw3gbo8M/s574/Captura%20de%20pantalla%202026-09-05%20152744.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="574" data-original-width="408" height="320" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj2IhBMRYmXJPhKa-VZ5N9vPceDfCsbi1VDPMVKJTiyc75MQYVzf9rR_p-Mb0vR6K75N9SN1H-BfOHXWahOKswZXW3C1S51FcDsRVZzsvHEEPSkF6_IhjPAb6gYeDPUG5noz4ak_jk91-x57lP5PT8tHPguZ-k1479-XnOz8xHilBKXss8nWU0Xw3gbo8M/s320/Captura%20de%20pantalla%202026-09-05%20152744.png" width="227" /></a></div><br /><p>Bueno creo que eso es todo saludos y espero les haya gustado Flamer</p><p><br /></p>