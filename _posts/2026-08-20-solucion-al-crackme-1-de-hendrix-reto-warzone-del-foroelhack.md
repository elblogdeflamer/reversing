---
layout: post
title: "Solucion al Crackme 1 De Hendrix Reto WarZone Del Foro.ElHacker.Net"
date: 2026-08-20
---

<p>Hola amigos hoy veremos la solución al crackme 1 de hendrix, sin más que decir aquí les dejo una foto del reto</p><p>&nbsp;</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjv-OVK2oFApb5g5TSPWytjVvdA4fGwBrx_gPSZsnM7gJzxVqmZfLWKF6ELKwxCEr1KHzw1-rGzGJc0bAgiZnrSJs3QceR3TpGES8QPBaCqARhWUJDQeSFd7aJuBOwPTKKj4guJFTv2P7KHLZbcPVkUgEDDMPLXTfxUNx1qVMczCK5u9jqJz5D2eXNFiZA/s338/Captura%20de%20pantalla%202026-08-19%20173145.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="293" data-original-width="338" height="277" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjv-OVK2oFApb5g5TSPWytjVvdA4fGwBrx_gPSZsnM7gJzxVqmZfLWKF6ELKwxCEr1KHzw1-rGzGJc0bAgiZnrSJs3QceR3TpGES8QPBaCqARhWUJDQeSFd7aJuBOwPTKKj4guJFTv2P7KHLZbcPVkUgEDDMPLXTfxUNx1qVMczCK5u9jqJz5D2eXNFiZA/s320/Captura%20de%20pantalla%202026-08-19%20173145.png" width="320" /></a></div><br /><p></p><p>Bueno ahora le pasamos el Exeinfo PE para ver que nos dice y esto nos arroja</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIClPNWQ9SRpTXsnsHpGOI0AdycXjJaPpjW388peHYPqrjNmMA-Iw2POUDqumkcet5ES1Z7brqEuLiqne5h0bB87HbzEO69ijVh9EHfJi8zOSczDgzs05xjQ8biHO7qKBeKXWmKeG7aG6IADRGiucZBYsSptLZlOmlxm_hMk9-SGgL2hLu25C9XbK3D3E/s545/Captura%20de%20pantalla%202026-08-19%20173330.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="264" data-original-width="545" height="194" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIClPNWQ9SRpTXsnsHpGOI0AdycXjJaPpjW388peHYPqrjNmMA-Iw2POUDqumkcet5ES1Z7brqEuLiqne5h0bB87HbzEO69ijVh9EHfJi8zOSczDgzs05xjQ8biHO7qKBeKXWmKeG7aG6IADRGiucZBYsSptLZlOmlxm_hMk9-SGgL2hLu25C9XbK3D3E/w400-h194/Captura%20de%20pantalla%202026-08-19%20173330.png" width="400" /></a></div><br /><p>Nos dice que está empacado con upx así que nos vamos a la consola y a escribir "upx -d" para ver que nos dice</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh0hzb9quPdPz3-Qq8ZvuSm2hzYhRTrkaKqVYvKeTuyZzd3GO91a1xbJ1Wd8LUlwbTp1tjHJlHQs-dmh_NWZB6LkbNabN-YtzZODzjRJuD2V_HrRdRn2a-qpr7GiKcPrdUJO2sDgnV_3CSx4n0OGeePmFfQs9PkOrq3LsjJKXWNwROS2X1kh_NQU_MppOM/s1114/Captura%20de%20pantalla%202026-08-19%20173534.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="462" data-original-width="1114" height="166" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh0hzb9quPdPz3-Qq8ZvuSm2hzYhRTrkaKqVYvKeTuyZzd3GO91a1xbJ1Wd8LUlwbTp1tjHJlHQs-dmh_NWZB6LkbNabN-YtzZODzjRJuD2V_HrRdRn2a-qpr7GiKcPrdUJO2sDgnV_3CSx4n0OGeePmFfQs9PkOrq3LsjJKXWNwROS2X1kh_NQU_MppOM/w400-h166/Captura%20de%20pantalla%202026-08-19%20173534.png" width="400" /></a></div><br /><p>Valla nos arroja error esto quiere decir que han modificado algo, no nos queda otra que desempacar a mano, así que nos vamos al depurador x32dbg y nos muestra la palabra <span style="color: #2b00fe;">pushad </span>así que solo presionamos, solo una vez F8, solo una vez y revisamos el registro ESP y asemos lo siguiente</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKvgH7yqbYgtavfmBOX9PD-xRvz6JSoDtz2y2GvcUlp7H7SAHWFaZqnLKdkrqTkxEjbNlJX7fvPrHP4zoXXgfIhMsWQaFL4y0FJv8QYNsj8QRS8dnwcz-1srKVPcLFBZJUrFbZp6gfmv9l0jU4C64VhtWxPe9KPaS-NnfOMDD_xwa02-3ewQ0DVndfhFc/s1649/Captura%20de%20pantalla%202026-08-19%20173928.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="375" data-original-width="1649" height="146" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKvgH7yqbYgtavfmBOX9PD-xRvz6JSoDtz2y2GvcUlp7H7SAHWFaZqnLKdkrqTkxEjbNlJX7fvPrHP4zoXXgfIhMsWQaFL4y0FJv8QYNsj8QRS8dnwcz-1srKVPcLFBZJUrFbZp6gfmv9l0jU4C64VhtWxPe9KPaS-NnfOMDD_xwa02-3ewQ0DVndfhFc/w640-h146/Captura%20de%20pantalla%202026-08-19%20173928.png" width="640" /></a></div><br /><p>Clic derecho y seleccionamos mostrar en el volcado&nbsp; y hay se mostró esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTmEyhJnctBoflZUxgEmI3E5oJAo_dI6Ty24TBbw4EnwfONH5jPwBnbCRGGceANSoqYJxnwT9Rn3eb05xeZHCbF1TmLDuQ4Kd_aGCUwYIrH72CCsR5k7Z2EcM5ChVUTbDJ5Kx82nVpfk6FaX4qJfW6V521aqp5PiIEeXo4sj1pM1jZEKr3iPugDuNXMHw/s1020/Captura%20de%20pantalla%202026-08-19%20174339.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="863" data-original-width="1020" height="339" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjTmEyhJnctBoflZUxgEmI3E5oJAo_dI6Ty24TBbw4EnwfONH5jPwBnbCRGGceANSoqYJxnwT9Rn3eb05xeZHCbF1TmLDuQ4Kd_aGCUwYIrH72CCsR5k7Z2EcM5ChVUTbDJ5Kx82nVpfk6FaX4qJfW6V521aqp5PiIEeXo4sj1pM1jZEKr3iPugDuNXMHw/w400-h339/Captura%20de%20pantalla%202026-08-19%20174339.png" width="400" /></a></div><br /><p>Hay nos muestra la dirección del Original Entry Point (OEP) asi que le ponemos un breakpoint en esa dirección y presionamos F9 y después nos vamos solo con F8 hasta llegar al main o que se muestre esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgFHM4oBsYAIrA5SSe6bIWAt8cBT-42cWrhIt6NBp2jafXPaCR6-CrhHvhnMzYGNMCssphikXjcaudIKUiOFJOhaig_xYUj91r7HOj83Z1yOj3Nl-ezF0bKDsi_sI4UR31QM3T2YCKDnq7fY-9zCfG3FLd3-zz9AJHy1p3TXoMHSquu0mUi-qsrn-3loWU/s1205/Captura%20de%20pantalla%202026-08-19%20174731.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="598" data-original-width="1205" height="199" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgFHM4oBsYAIrA5SSe6bIWAt8cBT-42cWrhIt6NBp2jafXPaCR6-CrhHvhnMzYGNMCssphikXjcaudIKUiOFJOhaig_xYUj91r7HOj83Z1yOj3Nl-ezF0bKDsi_sI4UR31QM3T2YCKDnq7fY-9zCfG3FLd3-zz9AJHy1p3TXoMHSquu0mUi-qsrn-3loWU/w400-h199/Captura%20de%20pantalla%202026-08-19%20174731.png" width="400" /></a></div><br /><p>Ahora lo vamos a dumpear de memoria para eso usamos Scylla y damos clic en</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh0pSJa0ONfqGTwLF8V-NSnHh78DvbfPEu4ghiZc8ogr4kVM98URM8qfYqm7LWv4UOyZxO-mh8fGdu_EaG-PQHZvjfaLGhT30LEFy3Oy3IhLVlVB8PbrjjUkZcBomO3OkftiRU8USpr6p4LkdRi8_yVCkwYxabKG-a3U_UeuABBa4U_xgaQ0OEh5SgpqPU/s653/Captura%20de%20pantalla%202026-08-19%20175022.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="653" data-original-width="597" height="400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh0pSJa0ONfqGTwLF8V-NSnHh78DvbfPEu4ghiZc8ogr4kVM98URM8qfYqm7LWv4UOyZxO-mh8fGdu_EaG-PQHZvjfaLGhT30LEFy3Oy3IhLVlVB8PbrjjUkZcBomO3OkftiRU8USpr6p4LkdRi8_yVCkwYxabKG-a3U_UeuABBa4U_xgaQ0OEh5SgpqPU/w366-h400/Captura%20de%20pantalla%202026-08-19%20175022.png" width="366" /></a></div><br /><p>Y al presionar Fix Dump seleccionamos el archivo Dump que se creó así</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjvqc45ctDj3KaQ9MBzpVIhcZCtspNGSDoZU_7TrwayiiDU92Y9SyT6-4egvvRoZ-M_ahCq88nnie4DIaR096fiBGZ5DlVtUW35qSjijML0Mwy4Ud7VPWVhzMY_WmyprMvjXvmz6cCC8QiohId5c8YAG_BeCgJTVhvH8Zt4PXeq3lsjOWPnmlk3cN5RfnI/s961/Captura%20de%20pantalla%202026-08-19%20175437.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="645" data-original-width="961" height="215" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjvqc45ctDj3KaQ9MBzpVIhcZCtspNGSDoZU_7TrwayiiDU92Y9SyT6-4egvvRoZ-M_ahCq88nnie4DIaR096fiBGZ5DlVtUW35qSjijML0Mwy4Ud7VPWVhzMY_WmyprMvjXvmz6cCC8QiohId5c8YAG_BeCgJTVhvH8Zt4PXeq3lsjOWPnmlk3cN5RfnI/s320/Captura%20de%20pantalla%202026-08-19%20175437.png" width="320" /></a></div><br /><p>Y nos crea un archivo llamado "Crackme1_dump_SCY.exe" y pues ya lo podemos abrir con el x32dbg y ya lo podemos tracear..... Bueno para empezar este crackme toma el nombre que ingresamos y calcula su longitud o sea el número de dígitos y los multiplica por 2 yo ingrese el nombre "polo" tiene 4 dígitos multiplicado por 2 son 8... Luego compara ese resultado 8 por la longitud de el serial que ingresamos yo ingrese "123456"</p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjOdupZbGgWSTJI_vY3aU909qpEZ4uhfk_lZzVLu8CkHUXYog2fnXSNlkNAc-ZB_GWi6vxHzVWpgAcEG9KjYEQ0Pez0bWX6Vw8IQJ44BNzwLWJ6ZkjZEYTrxrYU0N8swTCVs1e6XuefhROozpqih2Aopsc2WDBcj5MJvEuya_dtwVvbAOm6M9DlAZvSP68/s975/Captura%20de%20pantalla%202026-08-20%20062428.png" style="margin-left: 1em; margin-right: 1em; text-align: center;"><img border="0" data-original-height="629" data-original-width="975" height="206" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjOdupZbGgWSTJI_vY3aU909qpEZ4uhfk_lZzVLu8CkHUXYog2fnXSNlkNAc-ZB_GWi6vxHzVWpgAcEG9KjYEQ0Pez0bWX6Vw8IQJ44BNzwLWJ6ZkjZEYTrxrYU0N8swTCVs1e6XuefhROozpqih2Aopsc2WDBcj5MJvEuya_dtwVvbAOm6M9DlAZvSP68/s320/Captura%20de%20pantalla%202026-08-20%20062428.png" width="320" /></a><br /><div><br /></div>Como ven esa es la zona que les digo así que ingresaremos "polo" y como serial "12345678" y vemos que si pasa, ahora nos vamos hasta la dirección 00402774 donde vemos que toma los 2 primeros dígitos del serial&nbsp; "12" y más abajo una intrusión de multiplicación<div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgnTmEpUMt3XUSyM_mz4aMXHUXE3IUM_xCaEZP_HzAW6N4Keai4L_OZFzbmBhXoLag_kDo4KZ-dr17ghN623y3PolF357KEJ5qIp29VzkF6-WmJCKTv7lnjlzVBMY35bhS_Lov7fvR1zU51PFdvwge0LhFdDpQHUxjXd-dnJxZvJfR6HJlJzRppNoKov5w/s1587/Captura%20de%20pantalla%202026-08-19%20180637.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="641" data-original-width="1587" height="161" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgnTmEpUMt3XUSyM_mz4aMXHUXE3IUM_xCaEZP_HzAW6N4Keai4L_OZFzbmBhXoLag_kDo4KZ-dr17ghN623y3PolF357KEJ5qIp29VzkF6-WmJCKTv7lnjlzVBMY35bhS_Lov7fvR1zU51PFdvwge0LhFdDpQHUxjXd-dnJxZvJfR6HJlJzRppNoKov5w/w400-h161/Captura%20de%20pantalla%202026-08-19%20180637.png" width="400" /></a></div><br /><div><div>En la primera multiplicación lo hace por 56&nbsp;</div><div><br /></div><div>(49*56=2744)&nbsp; después el resultado lo multiplica por el valor ASCII de 2 que es 50</div><div><br /></div><div>(50*2744=137200) ese es el resultado...y más abajo vemos una intrusión de división</div></div><div>(137200 / 255=538) y sobran 10 o sea A en hexadecimal</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjPmNfDNh4zZS44Zxl7qs5qrMI_Oa6JPaeRpQAqrBsLG2wII4K533_SlO_W-8NcuGpaXkV17gQy3y7-mE8UoIpObU4fpXjVwMCFvwo3l0wKabhdxf4APgp0qQgMR5egsKHQ4nxctE_p4Ie8cfTX_s_38_8DrsBVT3VKR2-7hHuWqZ-1Ou_7BpHxSmnk5Rg/s1821/Captura%20de%20pantalla%202026-08-19%20181836.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="637" data-original-width="1821" height="140" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjPmNfDNh4zZS44Zxl7qs5qrMI_Oa6JPaeRpQAqrBsLG2wII4K533_SlO_W-8NcuGpaXkV17gQy3y7-mE8UoIpObU4fpXjVwMCFvwo3l0wKabhdxf4APgp0qQgMR5egsKHQ4nxctE_p4Ie8cfTX_s_38_8DrsBVT3VKR2-7hHuWqZ-1Ou_7BpHxSmnk5Rg/w400-h140/Captura%20de%20pantalla%202026-08-19%20181836.png" width="400" /></a></div><br /><div><div>Después multiplica el valor ASCII de "p" de "polo" por 2 y es E0 y el resultado es comparado por A</div><div>70 * 2= E0</div></div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhU3Xmt3_I0jANGe__t1mtU7LOZcXmFV2iAmZUR60M_QSuatm8MArwdOFIoIW59nXap-QQ0aZBDWqXDdIDG0bhKQHu46lRyspUJpl5ztyskw5TzbaEfSzDdpltBdeSwtIBAuzClBAHxidcFftVoMh9ZsCu-k93DHYpn3GpiruBFSDNpzI4T7NyJTFyzhDU/s953/Captura%20de%20pantalla%202026-08-19%20182650.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="445" data-original-width="953" height="186" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhU3Xmt3_I0jANGe__t1mtU7LOZcXmFV2iAmZUR60M_QSuatm8MArwdOFIoIW59nXap-QQ0aZBDWqXDdIDG0bhKQHu46lRyspUJpl5ztyskw5TzbaEfSzDdpltBdeSwtIBAuzClBAHxidcFftVoMh9ZsCu-k93DHYpn3GpiruBFSDNpzI4T7NyJTFyzhDU/w400-h186/Captura%20de%20pantalla%202026-08-19%20182650.png" width="400" /></a></div><br /><div><br /></div><div><div>Como vemos toma de 2 dígitos del serial y los multiplica el primero por 56 y después el resultado por el segundo digito y luego los divide por 255 y el residuo lo compara por el primer digito de el nombre por 2 y luego toma el "34" del serial y multiplica el valor ASCII del 3 que es 51 * 56 y el resultado por el valor ASCII de&nbsp; el 4 que es 52 para después dividirlo entre 255 y el residuo lo compara por el valor ASCII de "o" de el nombre "polo" que es</div><div><br /></div><div>111 * 2 = 222 y así sucesivamente con todos los dígitos del serial y con los dígitos del nombre.... Bueno espero me hayan entendido aquí les dejo el keygen</div></div><div><br /></div><div>
</div>



<div style="background-color: white; overflow-x: auto; overflow-y: hidden; overflow: auto hidden; width: 100%;">
<pre class="prettyprint"><code class="lang-js">
&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Crackme 1 De Hendrix  ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Generador De Claves Del Crackme 1 De Hendrix ...:::By Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;

&lt;label style="color:white;"&gt;Nombre:&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="nom" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar1()"&gt;&lt;br&gt;&lt;br&gt;

&lt;label style="color:white;"&gt;Serial:&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&amp;nbsp&lt;/label&gt;
&lt;input type="text" id="pass" size='50' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar2()"&gt;&lt;br&gt;&lt;br&gt;

&lt;input type="button"  value="Generar" onclick="genera()" id="boton1"&gt;
&lt;input type="button"  value="Automatico" onclick="auto()" id="boton2"&gt;
&lt;input type="button"  value="Limpiar" onclick="limpia()" id="boton3"&gt;
&lt;/center&gt;
&lt;script&gt;
let tiempo;
function copiar1() 
{
   let c=document.getElementById('nom'); 
   c.select();
   document.execCommand('copy');
}
//==================================================================================
function copiar2() 
{
   let c=document.getElementById('pass'); 
   c.select();
   document.execCommand('copy');
}
//==================================================================================
function limpia()
{
   document.getElementById("nom").value="";
   document.getElementById("pass").value="";
}
//==================================================================================
function auto()
{
   if(document.getElementById("boton2").value=="Automatico")
   {
      document.getElementById("boton2").value="Detener";
	  document.getElementById("boton1").disabled=true;
	  document.getElementById("boton3").disabled=true;
	  corre();
   }
   else
   {
      document.getElementById("boton2").value="Automatico";
	  document.getElementById("boton1").disabled=false;
	  document.getElementById("boton3").disabled=false;
	  clearTimeout(tiempo);
   }
}
//==================================================================================
function corre()
{
   let cadena="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890";
   let x,posi,nombre="";
   let largo=parseInt(Math.random() * (20 - 1) + 1);
   
   for(x=0;x&lt;largo;x++)
   {
      posi=parseInt(Math.random() * ((cadena.length - 1) - 0) + 0);
	  nombre+=cadena[posi];
   }
   document.getElementById("nom").value=nombre;
   genera();
   tiempo=setTimeout("corre()",10);
}
//==================================================================================
function genera()
{
   let x,digito,pass="",p;
   let nom=document.getElementById("nom").value;
   
    
   for(x=0;x&lt;nom.length;x++)
   {
      digito=nom[x].charCodeAt(0);
	  digito=digito * 2;
	  p=ciclo(digito);
	  if(p==0) 
	  {
	     pass="";
	     break;
	  }
      else 
      {
	     pass+=p;
      }	  
   }
   document.getElementById("pass").value=pass;
}
//==================================================================================
function ciclo(digito)
{
   let x,y,p;
   for(x=33;x&lt;=122;x++)
   {
      for(y=33;y&lt;=122;y++)
	  {
	     p=((x*56) * y) % 255;
         if(p==digito)
         {
		    return String.fromCharCode(x) + String.fromCharCode(y);
         }		 
	  }
   }
   alert("Error El Nombre No Tiene Password De Solucion");
   clearTimeout(tiempo);
   return 0;
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

</code></pre>
</div>






<div><br /></div><div>Aqui una foto del keygen</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgpzqb3z5yeKaCi2dnqvjVWYyBmn9gEv0nQIlQcgDW3RpBJXDhIBCpE2eEcr8ZX2xN97N0XBgIgA7t_WWnfmJRCRGydquiem5bkTn6NCNjoCxyp4X-Zr9PBVT3CeicKdf9DmHeul6t_BqhMDgbxeqrVE0ViXVEiAWgg2EqixlzXtTrI9S34Rf9E-4rAgv4/s866/Captura%20de%20pantalla%202026-08-20%20063348.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="231" data-original-width="866" height="106" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgpzqb3z5yeKaCi2dnqvjVWYyBmn9gEv0nQIlQcgDW3RpBJXDhIBCpE2eEcr8ZX2xN97N0XBgIgA7t_WWnfmJRCRGydquiem5bkTn6NCNjoCxyp4X-Zr9PBVT3CeicKdf9DmHeul6t_BqhMDgbxeqrVE0ViXVEiAWgg2EqixlzXtTrI9S34Rf9E-4rAgv4/w400-h106/Captura%20de%20pantalla%202026-08-20%20063348.png" width="400" /></a></div><br /><div>Ahora ingresamos la palabra "polon" y la contraseña y nos muestra esto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhyjYl88pjd1CLKtHpOybQ6YAw9QeAKLwi180qolffuOTwsqznETYzmQsM7sNRnOM7mzF962kyH9TXfirye8MPeHPVe_MtAefVsTkSfcAXFJWdq3ch2yFiIL5eifws9mHkljEoirBBzjG4cJg_wCnCVlbZm__PUnJg1kWtq-2eg9NmtR0j24jQKT_MeeT0/s366/Captura%20de%20pantalla%202026-08-20%20063524.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="298" data-original-width="366" height="261" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhyjYl88pjd1CLKtHpOybQ6YAw9QeAKLwi180qolffuOTwsqznETYzmQsM7sNRnOM7mzF962kyH9TXfirye8MPeHPVe_MtAefVsTkSfcAXFJWdq3ch2yFiIL5eifws9mHkljEoirBBzjG4cJg_wCnCVlbZm__PUnJg1kWtq-2eg9NmtR0j24jQKT_MeeT0/s320/Captura%20de%20pantalla%202026-08-20%20063524.png" width="320" /></a></div><br /><div><br /></div><div>Bueno amigo creo que eso es todo espero les haya gustado saludo Flamer</div><div><br /></div>