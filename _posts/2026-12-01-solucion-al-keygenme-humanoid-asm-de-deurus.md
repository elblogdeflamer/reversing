---
layout: post
title: "Solucion al KeygenME HuMaNoId ASM De deurus"
date: 2026-12-01
---

<div>Hola amigos hoy veremos el KeygenME HuMaNoId ASM de deurus es algo sencillo, pero divertido para los que recién inician en este mundo de la ingeniería inversa.... Así que primero le pasamos el Exeinfo PE y nos dice que está hecho en MASM o sea en ensamblador y no está empacado</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1bs9YNSuK1MQX4iuXnFltsSLfs_Vrt_U87dOflsUC_7plOc-YjNJmBMW2UoRGH5yZnNWXmZ77aYabdssGXBukKu_tJuRKQKhv4HE1b225f7RJWzAJ2o7T6C3cgxkHBUCH1yZyNPyicu9nekHoXcMadWMhKKoCxgcqnhbWwIAom-5LfRA701vwfRsYPYI/s542/Captura%20de%20pantalla%202026-12-01%20130252.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="256" data-original-width="542" height="151" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1bs9YNSuK1MQX4iuXnFltsSLfs_Vrt_U87dOflsUC_7plOc-YjNJmBMW2UoRGH5yZnNWXmZ77aYabdssGXBukKu_tJuRKQKhv4HE1b225f7RJWzAJ2o7T6C3cgxkHBUCH1yZyNPyicu9nekHoXcMadWMhKKoCxgcqnhbWwIAom-5LfRA701vwfRsYPYI/s320/Captura%20de%20pantalla%202026-12-01%20130252.png" width="320" /></a></div><br /><div>Ahora lo abriremos con el x32dbg y buscamos en los string el mensaje correcto y observamos lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMpg8uuJyLBSwW8yA95qkGkalLffgwEVEwWicZYrJL70mxNixjcyW4o0lO3FgJHeHUMoii2US73bmQxk1S11uQavYed1OcaxnlqCIHg8z9EkXFZc3eyuDU9ONpYS5Xh8w6OBr3KTKuUAEaqwmeJ-091FQ3SE09wPP-mRnhQyvBMScuC2fDzGd8BkeVCRc/s1360/Captura%20de%20pantalla%202026-12-01%20130707.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="302" data-original-width="1360" height="89" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMpg8uuJyLBSwW8yA95qkGkalLffgwEVEwWicZYrJL70mxNixjcyW4o0lO3FgJHeHUMoii2US73bmQxk1S11uQavYed1OcaxnlqCIHg8z9EkXFZc3eyuDU9ONpYS5Xh8w6OBr3KTKuUAEaqwmeJ-091FQ3SE09wPP-mRnhQyvBMScuC2fDzGd8BkeVCRc/w400-h89/Captura%20de%20pantalla%202026-12-01%20130707.png" width="400" /></a></div><br /><div>Se miran 3 cadenas string, también el mensaje correcto good boy, el mínimo que es de 3 dígitos y el separador de un guion - eso no lo dije en la imagen se me paso...así que damos doble clic al mensaje correcto y nos lleva a esta zona</div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYI9PwM5dx2FQRtsjZke5kfA5fz9p1sVRzrDKifrMaXFOfiopc5hSdfwqiJe6tzBcdw1P9ciH5wJmYACcXfpUW2okcBPKlaJt44fTx9dWwmOGFuOkccbWJgDOOKUjp_wVYjPtOGFh_ZVDkIQ7wqBQRSOXxb-JX4_D2-nlAUmm-ZXv-1_n27RNuK6bhDgI/s1558/Captura%20de%20pantalla%202026-12-01%20131245.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="864" data-original-width="1558" height="221" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYI9PwM5dx2FQRtsjZke5kfA5fz9p1sVRzrDKifrMaXFOfiopc5hSdfwqiJe6tzBcdw1P9ciH5wJmYACcXfpUW2okcBPKlaJt44fTx9dWwmOGFuOkccbWJgDOOKUjp_wVYjPtOGFh_ZVDkIQ7wqBQRSOXxb-JX4_D2-nlAUmm-ZXv-1_n27RNuK6bhDgI/w400-h221/Captura%20de%20pantalla%202026-12-01%20131245.png" width="400" /></a></div><br />Nos iremos hasta la linea&nbsp;004010E1 y ponemos un breakpoint</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMgYPsMXI55HGNaCbet-UCjOKdxNxLYc4EiamzD2Rv1M67GOoWDma37ock1fwqx8hMJF67Rms0paa30mfM5hRAvKV9mbdHDkZxGE_2Gy5D96NEN65zEJBqQ3UHuqQT0NsADJer0Sv3NdCegyTfP2lI3EHxjP4Tgrd8p7V7sqDXE2ZoCh0ykoK6RYCEhlI/s1577/Captura%20de%20pantalla%202026-12-01%20131812.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="841" data-original-width="1577" height="214" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiMgYPsMXI55HGNaCbet-UCjOKdxNxLYc4EiamzD2Rv1M67GOoWDma37ock1fwqx8hMJF67Rms0paa30mfM5hRAvKV9mbdHDkZxGE_2Gy5D96NEN65zEJBqQ3UHuqQT0NsADJer0Sv3NdCegyTfP2lI3EHxjP4Tgrd8p7V7sqDXE2ZoCh0ykoK6RYCEhlI/w400-h214/Captura%20de%20pantalla%202026-12-01%20131812.png" width="400" /></a></div><br /><div>Hay vemos que pregunta si es menor o igual a 2 para saltar y arriba de esa linea esta la API&nbsp;GetDlgItemTextA que es la encargada de tomar un valor string en este caso el nombre que ingresamos y pregunta si es menor o igual a 2 para saltar, asi que el nombre tiene que ser mayor o igual a 3 para que siga...Asi que lo ejecutamos y yo ingresare "polon" como nombre y serial "123456"</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVS2p-Yuvt8b3rEDvW8YC2z-Bfczs6muC0tMeX8tDPbzp_oC4VzuFv8foIpT71Rk_e4BdkxB4llD_8CRmQMZBB51FURw-m1kF_P7jCj5WUxLru3EgjN1sWOz3A41fWcVg9seH_dtFsGn32-GIsSBVtmIM4ZWUpq6VK_kdswDlqLCXKk-OEu0Fd0CwAWoI/s299/Captura%20de%20pantalla%202026-12-01%20132203.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="174" data-original-width="299" height="174" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVS2p-Yuvt8b3rEDvW8YC2z-Bfczs6muC0tMeX8tDPbzp_oC4VzuFv8foIpT71Rk_e4BdkxB4llD_8CRmQMZBB51FURw-m1kF_P7jCj5WUxLru3EgjN1sWOz3A41fWcVg9seH_dtFsGn32-GIsSBVtmIM4ZWUpq6VK_kdswDlqLCXKk-OEu0Fd0CwAWoI/s1600/Captura%20de%20pantalla%202026-12-01%20132203.png" width="299" /></a></div><br /><div>Damos clic en el boton y se detiene justo donde le indicamos, asi que nos vamos traceando y caemos en un ciclo que es este&nbsp;</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjNc-Re_h1fH17JUeVXG1utokY0QBjnBJpkIUBWA4rGiYHzed7ptS1sctirGbtauIYYZtueShZziGEQfNmToqR1cUnpEg7mYm0hp6BpGcc3Pf-wJ4IbDh5HnA7EZgBVZlSaDHyNskEeEPVbUNGrpUGbbT0dz5nuvxl_fY-eUsSk4u4_DKtZ8nljlP44Utg/s1791/Captura%20de%20pantalla%202026-12-01%20132543.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="875" data-original-width="1791" height="195" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjNc-Re_h1fH17JUeVXG1utokY0QBjnBJpkIUBWA4rGiYHzed7ptS1sctirGbtauIYYZtueShZziGEQfNmToqR1cUnpEg7mYm0hp6BpGcc3Pf-wJ4IbDh5HnA7EZgBVZlSaDHyNskEeEPVbUNGrpUGbbT0dz5nuvxl_fY-eUsSk4u4_DKtZ8nljlP44Utg/w400-h195/Captura%20de%20pantalla%202026-12-01%20132543.png" width="400" /></a></div><br /><div>Como podemos ver lo que hace este ciclo con ese pedazo de código preguntar si hay minúsculas para convertirlas a mayusculas, pueden ver en el DUMP de la imagen como que da el nombre de "polon" así que seguimos ya tenemos una parte de como se genera el serial, y ahora nos vamos traceando hasta la línea 0040112E</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjk_RQlbaNUVrx4Q0ux6CYRYepRR9uH5xI4vkqlJ8oT3h1fDnK7km9fwWrKVHGzVjiOKEMrWgQl6mXsVvnMwbFbgihw2ROBzdNN3V2JXWee2Fw7uKeznxZ2mv65r71aAYdzZM15G5PMgjfiMymuNwQkIxtWIRd6I3FgNy7e61Hr4bl7Lj_AU3zP8Fo4yB0/s1895/Captura%20de%20pantalla%202026-12-01%20133141.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="833" data-original-width="1895" height="176" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjk_RQlbaNUVrx4Q0ux6CYRYepRR9uH5xI4vkqlJ8oT3h1fDnK7km9fwWrKVHGzVjiOKEMrWgQl6mXsVvnMwbFbgihw2ROBzdNN3V2JXWee2Fw7uKeznxZ2mv65r71aAYdzZM15G5PMgjfiMymuNwQkIxtWIRd6I3FgNy7e61Hr4bl7Lj_AU3zP8Fo4yB0/w400-h176/Captura%20de%20pantalla%202026-12-01%20133141.png" width="400" /></a></div><br /><div>Como vemos toma el primer dígito que es la P y lo busca en la cadena que está en el registro EDI y nos da la posición en el registro ECX que nos dio 1A pero le resto 1 en la línea 00401133 y quedo 19 el registro ECX en hexadecimal</div><br /><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivFE_fWgM-jwXKd1QNSoe0bwdXbUk-4pbR3pAIKvQIbMKIjbjgqr5T9qmI5WnOIId6K_SmZSNEzsfbbcSvui07rHbiPS7IJuHttvPCCJjamB6iFZKAk0M_EupSwGp1D0xcMqQM3HhEcCyur8Tl5AK1rvSOHQ-spK_EJNPbvGUEngQe8wtyX-wvVJAJBZ8/s1776/Captura%20de%20pantalla%202026-12-01%20133706.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="844" data-original-width="1776" height="190" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivFE_fWgM-jwXKd1QNSoe0bwdXbUk-4pbR3pAIKvQIbMKIjbjgqr5T9qmI5WnOIId6K_SmZSNEzsfbbcSvui07rHbiPS7IJuHttvPCCJjamB6iFZKAk0M_EupSwGp1D0xcMqQM3HhEcCyur8Tl5AK1rvSOHQ-spK_EJNPbvGUEngQe8wtyX-wvVJAJBZ8/w400-h190/Captura%20de%20pantalla%202026-12-01%20133706.png" width="400" /></a></div><br /></div><div><br /></div><div>después líneas más abajo busca la posición 19 en la cadena de la imagen o está mejor dicho "AHyukjsdfkjsdfnPQU5xWERY67345aq9nFyR" ---cadena 1</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiySMSlkMfWWAAHvXCKFH9BEyTjSMXKATI0-6qBvVcleYaOzzjLDahsM5wvh1-bbaru2Pj3Fe63FzsHrkiCfciQP-cVJGKYg8C_9bKWCol0TOvmsHKEtiX0-zgEw8ri3L-udJxYIwXua7XiJFsFS1A30wyY-f8ygCTTXEupIecDXBcysmdqNM8105aMIoQ/s1748/Captura%20de%20pantalla%202026-12-01%20134140.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="905" data-original-width="1748" height="208" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiySMSlkMfWWAAHvXCKFH9BEyTjSMXKATI0-6qBvVcleYaOzzjLDahsM5wvh1-bbaru2Pj3Fe63FzsHrkiCfciQP-cVJGKYg8C_9bKWCol0TOvmsHKEtiX0-zgEw8ri3L-udJxYIwXua7XiJFsFS1A30wyY-f8ygCTTXEupIecDXBcysmdqNM8105aMIoQ/w400-h208/Captura%20de%20pantalla%202026-12-01%20134140.png" width="400" /></a></div><br /><div>Y nos da 7 y en la línea 00401160 más abajo lo almacena en una posición de memoria</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRipi37CmuYek2BlrlfsOi43f8wTIhrDWiUmUQwVAVeHDp_xmyAIW2E0ASm2k6Uc2QPkS5cBsx_joLjRR8ijVu3z_cZDalsO1e-9QRz52QR4IHnvNllK0BpyZxf2tXfWacAPbSfZsFl-4x4ywS4tQIHRd55d7J2DueQt2MpPsihvOqFhqB0Yj93iHTsSg/s789/Captura%20de%20pantalla%202026-12-01%20135220.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="411" data-original-width="789" height="209" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRipi37CmuYek2BlrlfsOi43f8wTIhrDWiUmUQwVAVeHDp_xmyAIW2E0ASm2k6Uc2QPkS5cBsx_joLjRR8ijVu3z_cZDalsO1e-9QRz52QR4IHnvNllK0BpyZxf2tXfWacAPbSfZsFl-4x4ywS4tQIHRd55d7J2DueQt2MpPsihvOqFhqB0Yj93iHTsSg/w400-h209/Captura%20de%20pantalla%202026-12-01%20135220.png" width="400" /></a></div><br /><div><br /></div><div><br /></div><div><div>Luego toma la O y la busca en la cadena madre</div><div><br /></div><div>"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ" ----cadena madre</div><div><br /></div><div>y ECX toma la posición para luego buscar esa misma posición en la cadena 2</div><div><br /></div><div>"o3zYzaI1982Tv2FasgjkkjhkjlJt5Dpe32Ax" ----cadena 2</div><div><br /></div><div>y seguimos trasenado y observamos que primero toma el primer dígito del nombre para luego buscar en la cadena madre la posición de ese dígito para después buscar en la cadena 1 el dígito de dicha posición y lo almacena en memoria para después tomar el segundo dígito y lo busca en la cadena madre y retorna la posición para después buscar en la cadena 2 el dígito de esa posición para almacenarlo en memoria y luego toma el dígito 3 lo busca en la cadena madre y, ya que tiene la posición lo busca en la cadena 1 y así sucesivamente...a ver si me entendieron o yo me enrede jajajaja</div></div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1eS4Nm2tTy_vQODxRw90ve0LC0BN8UMutbFvT9Wxf9ZnU8hfDWWWU8WqUaMZz8CsFUJpAH1BZ1otuvXcZDzZPPwY6jUAXULf1FBD55wC8ymhHhGV6oGjU4uqXzD7gPGitcmFEyqzGjpZM8K5a4rogszoo2eLkDX6UAc4ZNSgMHc1OkMTJPIcsIMV0M_k/s1482/Captura%20de%20pantalla%202026-12-01%20140338.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="729" data-original-width="1482" height="196" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1eS4Nm2tTy_vQODxRw90ve0LC0BN8UMutbFvT9Wxf9ZnU8hfDWWWU8WqUaMZz8CsFUJpAH1BZ1otuvXcZDzZPPwY6jUAXULf1FBD55wC8ymhHhGV6oGjU4uqXzD7gPGitcmFEyqzGjpZM8K5a4rogszoo2eLkDX6UAc4ZNSgMHc1OkMTJPIcsIMV0M_k/w400-h196/Captura%20de%20pantalla%202026-12-01%20140338.png" width="400" /></a></div><br />&nbsp; &nbsp;</div><div>Bueno ahora ya sabemos qué valor nos queda después líneas más abajo está una serie de operaciones estas</div><div><br /></div><div>








<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">0040117E | 0FB606                   | movzx eax,byte ptr ds:[esi]                       |
00401181 | 33C2                     | xor eax,edx                                       |
00401183 | C1E0 0A                  | shl eax,A                                         |
00401186 | 35 F7D04E0A              | xor eax,A4ED0F7                                   |
0040118B | 2D 9A020000              | sub eax,29A                                       |
00401190 | 03D8                     | add ebx,eax                                       |
00401192 | 46                       | inc esi                                           |
00401193 | 803E 00                  | cmp byte ptr ds:[esi],0                           |
00401196 | 75 E6                    | jne keygenme.40117E                               |
</code></pre></div>






















</div><div><br /></div><div>Aquí toma el primer dígito que es la P y hace un desplazamiento de bits a la izquierda, pero ojo aquí vemos que toma la Q</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXA9wNZAZzqxL6DJ8iWrBogw67myp__xbOsJqrItOd7ZJz1338FcaeZifDGiifCCaHr-w1dzhj8u44o410mEGJocNDpD8bk5bfurkeBVJioN2Pe33d-UqzPsE-c9oSBN-dSFXVLHIBuLTX9OV6wLqxhewXGUBIAyAZlekIQ7ByJECHB28BdVIiQIb5ETA/s1765/Captura%20de%20pantalla%202026-12-01%20141730.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="798" data-original-width="1765" height="181" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXA9wNZAZzqxL6DJ8iWrBogw67myp__xbOsJqrItOd7ZJz1338FcaeZifDGiifCCaHr-w1dzhj8u44o410mEGJocNDpD8bk5bfurkeBVJioN2Pe33d-UqzPsE-c9oSBN-dSFXVLHIBuLTX9OV6wLqxhewXGUBIAyAZlekIQ7ByJECHB28BdVIiQIb5ETA/w400-h181/Captura%20de%20pantalla%202026-12-01%20141730.png" width="400" /></a></div><br /><div><div>Y seguimos traceando para ver que sucede y vemos que se regresa en la línea 004011FB hay un salto JMP asía arriba o sea que da 2 vueltas y ahora toma el dígito 1 que es la P y busca en la posición en la cadena madre y para luego tomar esa posición y buscarla en la cadena 2 es al revés ahora&nbsp;</div><div><br /></div><div>digito 1 busca en la cadena madre la posición y en la cadena 2 el valor de esa posición</div><div>digito 2 busca en la cadena madre la posición y en la cadena 1 el valor de esa posición</div><div>digito 3 busca en la cadena madre la posición y en la cadena 2 el valor de esa posición</div><div>digito 4 busca en la cadena madre la posición y en la cadena 1 el valor de esa posición&nbsp;</div><div><br /></div><div>y el valor que nos queda es este</div></div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOgRHarNsXCZ0G1WAiWJUzd954OagDgyUv3WHcElflvDlnosqiz8vmu2x6KZiGd2QviLQITfxZFF_CReFfkp4ycfbRhIUrV3Gz7C1sKFnV7Q698x2KGWvSFIYnU9mb5tirDSb8fg3bc0LaWqhNQDNwqZpyWW2rOjKXQ_rojz9kcTdEPDycIVA-dBOdfdk/s1122/Captura%20de%20pantalla%202026-12-01%20142448.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="760" data-original-width="1122" height="271" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOgRHarNsXCZ0G1WAiWJUzd954OagDgyUv3WHcElflvDlnosqiz8vmu2x6KZiGd2QviLQITfxZFF_CReFfkp4ycfbRhIUrV3Gz7C1sKFnV7Q698x2KGWvSFIYnU9mb5tirDSb8fg3bc0LaWqhNQDNwqZpyWW2rOjKXQ_rojz9kcTdEPDycIVA-dBOdfdk/w400-h271/Captura%20de%20pantalla%202026-12-01%20142448.png" width="400" /></a></div><br /><div>Y ahora vemos en la foto que si toma la P</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRZzP0yqfU5zi3wfEnPbIregyLlWSEOIguvMFhlQUAAS6gwRk8XIXJNMy9PMtDIneaQ7wKCN8jm7YxznK9HwUfZXcYzGJ9Ii8ScNK3WkbhIADoBbzEKEjn4qWII4cHQxlcPEqxS4K_H_hL-IfbyqdIRCVE1sO78vOg6Qk5PKjnpdaL8bsp56Fa4xmH4W0/s1643/Captura%20de%20pantalla%202026-12-01%20142618.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="824" data-original-width="1643" height="200" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRZzP0yqfU5zi3wfEnPbIregyLlWSEOIguvMFhlQUAAS6gwRk8XIXJNMy9PMtDIneaQ7wKCN8jm7YxznK9HwUfZXcYzGJ9Ii8ScNK3WkbhIADoBbzEKEjn4qWII4cHQxlcPEqxS4K_H_hL-IfbyqdIRCVE1sO78vOg6Qk5PKjnpdaL8bsp56Fa4xmH4W0/w400-h200/Captura%20de%20pantalla%202026-12-01%20142618.png" width="400" /></a></div><br /><div><div>Así que nos vamos al desplazamiento de bits este agrega 10 ceros ala izquierda si 50 vale&nbsp;</div><div><br /></div><div>50--------0101 0000</div><div>14000---0101 0000 0000 0000 00</div><div><br /></div><div>Bueno las siguientes líneas es un xor con A4ED0F7 que en decimal es 172937463, después una resta de 666 y luego suma EBX con EAX y se repite el ciclo con la cantidad de dígitos del campo nombre para a después concatenar el resultado&nbsp;</div><div><br /></div><div>l6j6k&nbsp;</div><div><br /></div><div>con el resultado de las operaciones anteriores con un guion.... Bueno ahora les muestro mi keygen en JavaScript y HTML si lo quieren probar solo copean, pegan en el bloc de notas y aguardan como keygen.html</div></div><div><br /></div><div>




<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Del KeygenME De deurus  ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Del KeygenME De deurus  ...:::Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Nombre:&lt;/label&gt;
&lt;input type="text" id="nom" size='30' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;
&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()"&gt;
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
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{ 
   let nombre=document.getElementById("nom").value;
   let cadena1="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
   let cadena2="AHyukjsdfkjsdfnPQU5xWERY67345aq9nFyR";
   let cadena3="o3zYzaI1982Tv2FasgjkkjhkjlJt5Dpe32Ax";
   let x,digi,posi,sig=0,clave1="",clave2,eax,ebx=0;
   
   if(nombre.length&gt;2)
   {
      nombre=nombre.toUpperCase();
   
      for(x=0;x&lt;nombre.length;x++)
      {
         digi=nombre[x];
	 posi=cadena1.indexOf(digi);
	 if(sig==0)
	 {
	    clave1+=cadena3[posi];
	    sig++;
	 }
	 else
	 {
	     clave1+=cadena2[posi];
	     sig=0;
	 }
      }
   
      for(x=0;x&lt;nombre.length;x++)
      {
         eax=nombre[x].charCodeAt(0);
	 eax = (eax &lt;&lt; (10 &amp; 0x1F)) &gt;&gt;&gt; 0;
	 eax = eax ^ 172937463;
	 eax = eax - 666;
	 ebx = ebx + eax;
      }
	  document.getElementById("pass").value=clave1 + "-" + ebx;
   } 
   else
   {
      alert("Error Ingresa Un Nombre Mayor a 2 Digitos");
   }
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

</code></pre></div>








</div><div><br /></div><div>Aqui una foto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEir8JRGcajUtF6xN4hVxs-49FHBgyY3Oqq3irnyahDFvE1jJc6vVUP9ib1Uazgeovqki5No11KaoitBLZfKuwD8m9EBVbCScNwOxHBhKEyoXBhAV0GDOXCahbCF9sKhCUZ_C_KWXH_b8iU3ngvt1nhlHCYWlNVHv8atq0LShPH_heUe-304U4dykv1pWlk/s967/Captura%20de%20pantalla%202026-12-01%20143840.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="220" data-original-width="967" height="91" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEir8JRGcajUtF6xN4hVxs-49FHBgyY3Oqq3irnyahDFvE1jJc6vVUP9ib1Uazgeovqki5No11KaoitBLZfKuwD8m9EBVbCScNwOxHBhKEyoXBhAV0GDOXCahbCF9sKhCUZ_C_KWXH_b8iU3ngvt1nhlHCYWlNVHv8atq0LShPH_heUe-304U4dykv1pWlk/w400-h91/Captura%20de%20pantalla%202026-12-01%20143840.png" width="400" /></a></div><br /><div>Asi que ingresamos los datos y nos arroja esto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5s3Ozn-9qXAo29TTEzYCS9BoyfyVps3jWCw5BvCpoAI4sMwdtggm2_g4hbKNK6fwICZm-9ZxfpQ5Zl3Ts17u5WKHen9IkGgc10hHalnmXTpmccry4A7kKv3UR_n4_bwmkuDCOU-Pc_cnFRiK5AJx6GwArWxDPJJYROKp3Fpp_mEaFh32z3N8WdMifl_s/s436/Captura%20de%20pantalla%202026-12-01%20143957.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="323" data-original-width="436" height="237" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5s3Ozn-9qXAo29TTEzYCS9BoyfyVps3jWCw5BvCpoAI4sMwdtggm2_g4hbKNK6fwICZm-9ZxfpQ5Zl3Ts17u5WKHen9IkGgc10hHalnmXTpmccry4A7kKv3UR_n4_bwmkuDCOU-Pc_cnFRiK5AJx6GwArWxDPJJYROKp3Fpp_mEaFh32z3N8WdMifl_s/s320/Captura%20de%20pantalla%202026-12-01%20143957.png" width="320" /></a></div><br /><div>Bueno eso es todo por hoy saludos Flamer y espero me hayan entendido y les haya gustado</div>