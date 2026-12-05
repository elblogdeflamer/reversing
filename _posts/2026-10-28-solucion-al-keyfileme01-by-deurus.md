---
layout: post
title: "Solucion Al KeyFileMe#01 by deurus"
date: 2026-10-28
---

<div>Hola amigos hoy veremos un reto del usuario deurus es un keyfile(lo baje de crackmes.one y de hay saque el nombre de usuario) es un reto igual que un crackme solo con la diferencia que el serial se guarda en un archivo no se escribe en un cuadro de texto como los demás retos, aquí una foto del reto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1PUXGTWTArUs7vx0Y8mgOg_lGQxX0jj3LRQCwKL7mnTCfH-mK38GPYBYB6HI-0VdmZ4Xy5qg27kbpdyJd4Z4pIN1qNBg43TAN2IwJyrKF8GqK0dliRIcIhh3o9H8Ws7k5GSfg-eta0rkzLLhtD47i9cm02sfgMax4vNGZUAa1CnV5s8_69JTE3j9hbec/s307/Captura%20de%20pantalla%202026-10-27%20144057.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="238" data-original-width="307" height="238" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1PUXGTWTArUs7vx0Y8mgOg_lGQxX0jj3LRQCwKL7mnTCfH-mK38GPYBYB6HI-0VdmZ4Xy5qg27kbpdyJd4Z4pIN1qNBg43TAN2IwJyrKF8GqK0dliRIcIhh3o9H8Ws7k5GSfg-eta0rkzLLhtD47i9cm02sfgMax4vNGZUAa1CnV5s8_69JTE3j9hbec/s1600/Captura%20de%20pantalla%202026-10-27%20144057.png" width="307" /></a></div><br /><div>Damos clic en el botón aceptar y se cierra, así que lo abrimos con x32dbg y buscaremos como se llama el archivo que leerá la contraseña, asi que buscamos en los string el mensaje que nos muestra arriba y aquí esta</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjLZof5QQCwGKGnOwoRsP9WazUFBOFepTl8fqjRcZ0Fd998lb2FaaN6kXc_JWhjXcYqYOUhMX3Wycwkzf8sRU_Byj6fwZ3a-hZg9VrWNz_jbx1Rd1fFMnwg3t5swL_fpEVw_hCZQM9OuX8zdzZyg3P9_kBsrxRwhDFUew7fg46YeNrWDe5FYynAZwoZeEo/s913/Captura%20de%20pantalla%202026-10-27%20144842.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="291" data-original-width="913" height="127" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjLZof5QQCwGKGnOwoRsP9WazUFBOFepTl8fqjRcZ0Fd998lb2FaaN6kXc_JWhjXcYqYOUhMX3Wycwkzf8sRU_Byj6fwZ3a-hZg9VrWNz_jbx1Rd1fFMnwg3t5swL_fpEVw_hCZQM9OuX8zdzZyg3P9_kBsrxRwhDFUew7fg46YeNrWDe5FYynAZwoZeEo/w400-h127/Captura%20de%20pantalla%202026-10-27%20144842.png" width="400" /></a></div><br /><div>Así que damos doble clic en él y nos manda a esta zona... Nota: en la imagen de arriba nos muestra el mensaje correcto y el incorrecto, pero eso lo veremos después</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzxIBzxB0BvOdjHDhE_YKnra-OOZY8GahVoK6xUEj5v14XxqCNPF1TfaeY1kczrZ5GcoFdp1qaC4gGvkXn371MjN6J1PHpFFX036BwLbYi-UdSmoOdBcfNlFFdukZhOAqiJOyhPd5iIrmAo3uQ4wNX9Nn8xl1uKoGKY27oldiaJk5qCPxZpDkyNkgI7lY/s1251/Captura%20de%20pantalla%202026-10-27%20145200.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="447" data-original-width="1251" height="143" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzxIBzxB0BvOdjHDhE_YKnra-OOZY8GahVoK6xUEj5v14XxqCNPF1TfaeY1kczrZ5GcoFdp1qaC4gGvkXn371MjN6J1PHpFFX036BwLbYi-UdSmoOdBcfNlFFdukZhOAqiJOyhPd5iIrmAo3uQ4wNX9Nn8xl1uKoGKY27oldiaJk5qCPxZpDkyNkgI7lY/w400-h143/Captura%20de%20pantalla%202026-10-27%20145200.png" width="400" /></a></div><div><br /></div><div>Así que ponemos un breakpoint como lo muestra la imagen, pero al parecer en la imagen se puede ver un string que dice "key.txt" al parecer así se llamara el archivo, asi que lo ejecutamos y vemos que nos muestra</div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiJr6r-AAUbK-X9rUCzOI_GsPANWwecmTbAQTP0OC-rmvZGgzhEDkR1P5xjsGrXntsnkbPKGeqPrMoX29GFKTJz5SjLYaSABKPll9v0qyRyasN87Jup8bhtK4Il3MCNXCB8rO27uo0GdSOfyMINfI-bO9x3NqOdiEBuAE4BtM7pMXYoLAicYMpcK19cc40/s1450/Captura%20de%20pantalla%202026-10-27%20145510.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="442" data-original-width="1450" height="122" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiJr6r-AAUbK-X9rUCzOI_GsPANWwecmTbAQTP0OC-rmvZGgzhEDkR1P5xjsGrXntsnkbPKGeqPrMoX29GFKTJz5SjLYaSABKPll9v0qyRyasN87Jup8bhtK4Il3MCNXCB8rO27uo0GdSOfyMINfI-bO9x3NqOdiEBuAE4BtM7pMXYoLAicYMpcK19cc40/w400-h122/Captura%20de%20pantalla%202026-10-27%20145510.png" width="400" /></a></div><br /><div>Y si hay esta la ruta, entonces el archivo se llama "key.txt" así que pasamos a crearlo para ver que sucede y adentro le ponemos "123456" y vemos que ahora al ejecutarlo no se cierra, entonces ahora nos iremos de nuevo a los string y buscamos el mensaje de registrado</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhK8oIZnnB1a_g69g9_v1ZkgKi3iz0lDuAasvswRCcrp51kPPzqHO3G711M7yAxOaRAvYCswNZ0t9XNGuw-iWNS_kis1QGH2BH3eXWAv0K3Y7PiM9tDio8SOcA33yWrm8ivcaJaiDr1USvjMm9RRNt3Ayg2_2bHL3aGkIVyyPLXEZRcHEnv7UqZ3raGwQw/s1274/Captura%20de%20pantalla%202026-10-27%20174436.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="309" data-original-width="1274" height="98" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhK8oIZnnB1a_g69g9_v1ZkgKi3iz0lDuAasvswRCcrp51kPPzqHO3G711M7yAxOaRAvYCswNZ0t9XNGuw-iWNS_kis1QGH2BH3eXWAv0K3Y7PiM9tDio8SOcA33yWrm8ivcaJaiDr1USvjMm9RRNt3Ayg2_2bHL3aGkIVyyPLXEZRcHEnv7UqZ3raGwQw/w400-h98/Captura%20de%20pantalla%202026-10-27%20174436.png" width="400" /></a></div><br /><div>Y nos lleva a esta zona&nbsp;</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjtI1nZg-ipXueK-PzlmCOppQ4XdrqUH-uKtz4SuLmA0k9Ll_uxTSwEkC6wWl10S_GLlodYDmE4FUKyZvNr9IIVBp825y1IzgW6hAkTNnKKzSwLjsJXWPOG7ZdF87r30ebH-4KlPvunLn_zVEzwVjpxzQMuhOLQ6Qp__EbiLa9aDBfYqAW490uYspx95mc/s1286/Captura%20de%20pantalla%202026-10-27%20174627.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="722" data-original-width="1286" height="225" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjtI1nZg-ipXueK-PzlmCOppQ4XdrqUH-uKtz4SuLmA0k9Ll_uxTSwEkC6wWl10S_GLlodYDmE4FUKyZvNr9IIVBp825y1IzgW6hAkTNnKKzSwLjsJXWPOG7ZdF87r30ebH-4KlPvunLn_zVEzwVjpxzQMuhOLQ6Qp__EbiLa9aDBfYqAW490uYspx95mc/w400-h225/Captura%20de%20pantalla%202026-10-27%20174627.png" width="400" /></a></div><br /><div>Como vemos en esas líneas compara así que más arriba se genera el serial así que nos vamos hasta la línea 004654A2 y miramos que compara 6 con 14 que en decimal es 20</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWBK8ygEEssxg4i5rSSLkU75_l6rlNVCUp0La2yPsPDDaPVUNzbtYD0vcDY7N3mLc1dxDNrhkTe7Z302lIK6o-7H0QJgcuOHR5QHjeDkdgKlqUlEwv_jIWQiKUacfSrpp7bDbWSKF31SkRhg3sbjRo6r_X67lFrvr1HjaRScIeugXjxeSBZkEBeY329sg/s1473/Captura%20de%20pantalla%202026-10-27%20175205.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="336" data-original-width="1473" height="91" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWBK8ygEEssxg4i5rSSLkU75_l6rlNVCUp0La2yPsPDDaPVUNzbtYD0vcDY7N3mLc1dxDNrhkTe7Z302lIK6o-7H0QJgcuOHR5QHjeDkdgKlqUlEwv_jIWQiKUacfSrpp7bDbWSKF31SkRhg3sbjRo6r_X67lFrvr1HjaRScIeugXjxeSBZkEBeY329sg/w400-h91/Captura%20de%20pantalla%202026-10-27%20175205.png" width="400" /></a></div><br /><div>Como vemos esta comparando lo que está dentro del archivo que son 6 dígitos con 20, eso quiere decir que el serial a buscar es de 20 dígitos, así que le pondremos 20 dígitos al archivo "key.txt" yo le pondré como serial "1234567890abcdefghij" y pasamos el primer filtro, pero ahora nos topamos con otro este</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgj6RVNMRlCZOocsnBOetxrCyNIW5eG7SX75Ws7KBy-Sp8GXM2q4zMrYHoSgYOctNUfOkBUbmYb5eo28fZVlHeWyrEWvVDGOVqlqr3bnAWJQUFu5Q1UEbJMQ5s0zvAlkwC1BzLRUPhx3wYFNZ50ifuLGG4H4sZ7J8L8ybAQ0TEC4-_ytG1c9SwAhbzdTj4/s1176/Captura%20de%20pantalla%202026-10-27%20181418.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="455" data-original-width="1176" height="155" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgj6RVNMRlCZOocsnBOetxrCyNIW5eG7SX75Ws7KBy-Sp8GXM2q4zMrYHoSgYOctNUfOkBUbmYb5eo28fZVlHeWyrEWvVDGOVqlqr3bnAWJQUFu5Q1UEbJMQ5s0zvAlkwC1BzLRUPhx3wYFNZ50ifuLGG4H4sZ7J8L8ybAQ0TEC4-_ytG1c9SwAhbzdTj4/w400-h155/Captura%20de%20pantalla%202026-10-27%20181418.png" width="400" /></a></div><br /><div><br /></div><div>Y si entramos en el CALL de arriba contiene este código</div><div><br /></div><div>

<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">004653B3 | 8BF0                     | mov esi,eax                                    | esi:"1234567890abcdefghij"
004653B5 | 33C0                     | xor eax,eax                                    |
004653B7 | EB 09                    | jmp keyfileme#01.4653C2                        |
004653B9 | 80C2 D0                  | add dl,D0                                      |
004653BC | 80EA 0A                  | sub dl,A                                       |
004653BF | 73 09                    | jae keyfileme#01.4653CA                        |
004653C1 | 46                       | inc esi                                        | esi:"1234567890abcdefghij"
004653C2 | 8A16                     | mov dl,byte ptr ds:[esi]                       | esi:"1234567890abcdefghij"
004653C4 | 84D2                     | test dl,dl                                     |
004653C6 | 75 F1                    | jne keyfileme#01.4653B9                        |
004653C8 | B0 01                    | mov al,1                                       |
004653CA | 5E                       | pop esi                                        | esi:"1234567890abcdefghij"
004653CB | 5B                       | pop ebx                                        | ebx:"1234567890abcdefghij"
004653CC | C3                       | ret                                            |
</code></pre></div>



</div><div><br /></div><div>Así que lo traceamos y averiguamos que solo acepta números, si ponemos letras nos rebota el salto, así que modificamos el serial del archivo yo pondré "01234567890123456789"</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgeeKknY8ain4yEFLPKyDS-NpyugJUB8XLAVpr7krfSR2zlZbCQOvewFIa5gz7e0vtU27Ic9laq6rA2FFnd_Q3A_2ePIYP50ezQtda3jqSjPt-48_oU6A-VqbBCVXMbiU4TdbPNvQIWEQ6F9q4kQ7ftYtryGTgN5l3MyT9rqhsPOuqos2VQgi5SJ6XFRqo/s1326/Captura%20de%20pantalla%202026-10-27%20182047.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="564" data-original-width="1326" height="170" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgeeKknY8ain4yEFLPKyDS-NpyugJUB8XLAVpr7krfSR2zlZbCQOvewFIa5gz7e0vtU27Ic9laq6rA2FFnd_Q3A_2ePIYP50ezQtda3jqSjPt-48_oU6A-VqbBCVXMbiU4TdbPNvQIWEQ6F9q4kQ7ftYtryGTgN5l3MyT9rqhsPOuqos2VQgi5SJ6XFRqo/w400-h170/Captura%20de%20pantalla%202026-10-27%20182047.png" width="400" /></a></div><br /><div>Ahora pondré como serial en el archivo&nbsp; "11111222223333344444" y nos muestra lo siguiente</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhmXV_mJhEXjuS7HMXdenyjSOhHQWdpeFZjgHCyyjIkzcTppPcQbrofSLj7-9VCc-D8xyljr9KYSPWO-BODl-91EVeRwdWEFl5uhZqQordAaRJuq7ka_xpjBuIKkmPM4RYzy7tBL1IRL_ekhNgJtKM5OMEmjDV5ZMmlMkVLtZIsJO4pyNLBZWEpGADSajw/s1240/Captura%20de%20pantalla%202026-10-27%20182453.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="678" data-original-width="1240" height="219" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhmXV_mJhEXjuS7HMXdenyjSOhHQWdpeFZjgHCyyjIkzcTppPcQbrofSLj7-9VCc-D8xyljr9KYSPWO-BODl-91EVeRwdWEFl5uhZqQordAaRJuq7ka_xpjBuIKkmPM4RYzy7tBL1IRL_ekhNgJtKM5OMEmjDV5ZMmlMkVLtZIsJO4pyNLBZWEpGADSajw/w400-h219/Captura%20de%20pantalla%202026-10-27%20182453.png" width="400" /></a></div><br /><div>Ahora si seguimos ya sabremos que pasa con cada parte del serial y vemos que xorea 11111 con&nbsp;34256</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeTl-rG8j19WX0vUmeMB9krrC1VA2XpOzUY3Umm5i0wGNOv2Wf2FVXCnqWCv3FmqV7HWbStuOshgRxSw0PnLDNi2wX7_nqKMLP3mZ-gxHgocaR434KjqHomRqTkHN-NL0GjNcSKiz_sMPOJTPGQqVjBQVN-YeS9meVGikCDxdKZUgQjkUA_E2wkjFiw6M/s1691/Captura%20de%20pantalla%202026-10-27%20183015.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="707" data-original-width="1691" height="168" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjeTl-rG8j19WX0vUmeMB9krrC1VA2XpOzUY3Umm5i0wGNOv2Wf2FVXCnqWCv3FmqV7HWbStuOshgRxSw0PnLDNi2wX7_nqKMLP3mZ-gxHgocaR434KjqHomRqTkHN-NL0GjNcSKiz_sMPOJTPGQqVjBQVN-YeS9meVGikCDxdKZUgQjkUA_E2wkjFiw6M/w400-h168/Captura%20de%20pantalla%202026-10-27%20183015.png" width="400" /></a></div><br /><div>Y más abajo xorea 33333 con 65798 y nos da x resultado, así que vemos que solo toma 2 partes del código, la primera y la tercera aquí les dejo el código de generación del serial</div><div><br /></div><div>



<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">0046551B | 8BF0                     | mov esi,eax                                    |
0046551D | 81F6 D0850000            | xor esi,85D0                                   |
00465523 | 8B45 E0                  | mov eax,dword ptr ss:[ebp-20]                  | [ebp-20]:"33333"
00465526 | E8 FD34FAFF              | call keyfileme#01.408A28                       |
0046552B | 8BF8                     | mov edi,eax                                    |
0046552D | 81F7 06010100            | xor edi,10106                                  |
00465533 | 8BC6                     | mov eax,esi                                    |
00465535 | 25 01000080              | and eax,80000001                               |
0046553A | 79 05                    | jns keyfileme#01.465541                        |
0046553C | 48                       | dec eax                                        |
0046553D | 83C8 FE                  | or eax,FFFFFFFE                                |
00465540 | 40                       | inc eax                                        |
00465541 | 0FB755 FE                | movzx edx,word ptr ss:[ebp-2]                  |
00465545 | 33C2                     | xor eax,edx                                    |
00465547 | 8945 DC                  | mov dword ptr ss:[ebp-24],eax                  |
0046554A | 8BC7                     | mov eax,edi                                    |
0046554C | C1E0 03                  | shl eax,3                                      |
0046554F | 0FB755 FC                | movzx edx,word ptr ss:[ebp-4]                  |
00465553 | 33C2                     | xor eax,edx                                    |
00465555 | 8945 D4                  | mov dword ptr ss:[ebp-2C],eax                  |
00465558 | 8BC6                     | mov eax,esi                                    |
0046555A | 99                       | cdq                                            |
0046555B | F77D D4                  | idiv dword ptr ss:[ebp-2C]                     |
0046555E | 3355 DC                  | xor edx,dword ptr ss:[ebp-24]                  |
00465561 | 03D7                     | add edx,edi                                    |
00465563 | 8995 F0FDFFFF            | mov dword ptr ss:[ebp-210],edx                 |
</code></pre></div>





</div><div><br /></div><div>Bueno si analizan el código verán que en la línea 00465541...EDX toma el valor 1B desde una dirección de memoria</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidcJEytc5DcukrU_SkZFjTqFf1mZ-45BXIgIosXY9d7lai6Mb4i5yMtr9Lb-qcs7tLSYFvJH1jHkUrHUGNauD9n5J_W0qPWtePOB17XhM6cf9tzA8Yz80LFfMTyVBbG2BhAHZ8rQp_fBLujO6_atZ8-n9VulXc_JACDq3fkExoPuxS4CKNXh7BrqKvRbE/s1059/Captura%20de%20pantalla%202026-10-27%20184141.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="606" data-original-width="1059" height="229" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidcJEytc5DcukrU_SkZFjTqFf1mZ-45BXIgIosXY9d7lai6Mb4i5yMtr9Lb-qcs7tLSYFvJH1jHkUrHUGNauD9n5J_W0qPWtePOB17XhM6cf9tzA8Yz80LFfMTyVBbG2BhAHZ8rQp_fBLujO6_atZ8-n9VulXc_JACDq3fkExoPuxS4CKNXh7BrqKvRbE/w400-h229/Captura%20de%20pantalla%202026-10-27%20184141.png" width="400" /></a></div><br /><div>Y en la línea 0046554F....EDX vuelve a tomar otro valor desde otra dirección que es A</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMBIGwnemoRmQgFjiB7yiRyOmh3ZvmC8YKKq1jW49cZ_TDa33VtevHWNDEmqCY8Bi7r7vsasqDEsEt_kxC6DHlwmfXDVdxo9ZJK30-voyiguBG9rZWXiuORA2uCzuQ2iLqvlR_VtFgHwdkVMArZ57WZMnjiu7GWOGZb-lm6BhTxD_ONPXdnPFBSqmxhOs/s1211/Captura%20de%20pantalla%202026-10-27%20184421.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="511" data-original-width="1211" height="169" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMBIGwnemoRmQgFjiB7yiRyOmh3ZvmC8YKKq1jW49cZ_TDa33VtevHWNDEmqCY8Bi7r7vsasqDEsEt_kxC6DHlwmfXDVdxo9ZJK30-voyiguBG9rZWXiuORA2uCzuQ2iLqvlR_VtFgHwdkVMArZ57WZMnjiu7GWOGZb-lm6BhTxD_ONPXdnPFBSqmxhOs/w400-h169/Captura%20de%20pantalla%202026-10-27%20184421.png" width="400" /></a></div><br /><div>Si se preguntan que son esos valores pues les cuento el valor 1B es el día 27 en decimal y la A es el mes 10 en decimal que es octubre... Ahora veremos de donde toma esos valores para eso nos vamos a los módulos y pondremos un breakpoint en la API&nbsp;<span style="color: red;">GetLocalTime</span> esta</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis2j7cpJsiSXXpaxw_2dZzIz0y2lFkU5p5UuivoTqzZ9OWCstj6oI650ACiyrpBPUMez0Qa74bPTLBLbrWwjK_njtRZGSCOmqdslEjcF_ChozxtCXgsykHIBqmJCb-ZZTOGbZOKh1G_ETjrCdZBr5N-yp0D9BcdYW2LYyZgEOYwIZGF4ds41sDQh7wXQM/s922/Captura%20de%20pantalla%202026-10-27%20184851.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="202" data-original-width="922" height="88" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis2j7cpJsiSXXpaxw_2dZzIz0y2lFkU5p5UuivoTqzZ9OWCstj6oI650ACiyrpBPUMez0Qa74bPTLBLbrWwjK_njtRZGSCOmqdslEjcF_ChozxtCXgsykHIBqmJCb-ZZTOGbZOKh1G_ETjrCdZBr5N-yp0D9BcdYW2LYyZgEOYwIZGF4ds41sDQh7wXQM/w400-h88/Captura%20de%20pantalla%202026-10-27%20184851.png" width="400" /></a></div><br /><div>Y se detiene justo en la API y traceamos un poco con F8 y vemos en los registros los valores que les mencione</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWELORvF9ll4SxcQ0UK0q2906GtlKVPKBEHsWP_35ff6HkFe2gOItB0WI2hgY8-tXwhyphenhyphenqY_esFkbypxHjV7R53xVN47YpnHAa-tdY5kxvDsOqu2FhXhJ6dEPu96NERpOjyBcsikiJBPyoqdfvTFo7QtZ1OT6FFKZWNtnVF5tdbsEi6TJa2sOZNpcyJqTM/s1815/Captura%20de%20pantalla%202026-10-27%20185348.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="740" data-original-width="1815" height="163" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWELORvF9ll4SxcQ0UK0q2906GtlKVPKBEHsWP_35ff6HkFe2gOItB0WI2hgY8-tXwhyphenhyphenqY_esFkbypxHjV7R53xVN47YpnHAa-tdY5kxvDsOqu2FhXhJ6dEPu96NERpOjyBcsikiJBPyoqdfvTFo7QtZ1OT6FFKZWNtnVF5tdbsEi6TJa2sOZNpcyJqTM/w400-h163/Captura%20de%20pantalla%202026-10-27%20185348.png" width="400" /></a></div><br /><div>Bueno ya que saben de donde salen esos valores 1B y A y que toma los primeros 5 dígitos del serial y los otros 5 dígitos de la tercera parte del serial, hace las operaciones del código que les deje arriba y al final en la línea 00465611 compara si es menor que 65000</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgG1OcXjcOefubyxK8wys6hsK618_tMVNt4swaohUj_Hj4Kwzxxcsv4O8Aj3Ak17s_SgxfFzQ7uMK6c40_q89YG3vy1_K4O33z7Tq3X1q7nol1Fh193yf4zJE2bV0Jo5MtdtXKOk4O3mACaI6FlkrkCU_ap-Xqpli5ZDil0aygX-ZcYPxq8SW_e-piNHEc/s1287/Captura%20de%20pantalla%202026-10-27%20191255.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="559" data-original-width="1287" height="174" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgG1OcXjcOefubyxK8wys6hsK618_tMVNt4swaohUj_Hj4Kwzxxcsv4O8Aj3Ak17s_SgxfFzQ7uMK6c40_q89YG3vy1_K4O33z7Tq3X1q7nol1Fh193yf4zJE2bV0Jo5MtdtXKOk4O3mACaI6FlkrkCU_ap-Xqpli5ZDil0aygX-ZcYPxq8SW_e-piNHEc/w400-h174/Captura%20de%20pantalla%202026-10-27%20191255.png" width="400" /></a></div><br /><div><br /></div><div>Y líneas más abajo en la línea 0046561D pregunta si es mayor a 9000</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh91wK_Pw9yjh1KyCYaqdIAEBqgVDb_EbR_mDiFA3PDgVBZtWWNjHOquEOv4RvkgDTs9gcBIRbHuDS-1Cn38376KCQZgattYD7xF2V2F_HkZ_Atho8-iRXcIKIbZRI4hAuO4zs1Br6131qR-3wqgk6BOpaN6M4-vyhxomqbWCfOVuINucgtPonYLiGv2EE/s1914/Captura%20de%20pantalla%202026-10-27%20191418.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="596" data-original-width="1914" height="125" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh91wK_Pw9yjh1KyCYaqdIAEBqgVDb_EbR_mDiFA3PDgVBZtWWNjHOquEOv4RvkgDTs9gcBIRbHuDS-1Cn38376KCQZgattYD7xF2V2F_HkZ_Atho8-iRXcIKIbZRI4hAuO4zs1Br6131qR-3wqgk6BOpaN6M4-vyhxomqbWCfOVuINucgtPonYLiGv2EE/w400-h125/Captura%20de%20pantalla%202026-10-27%20191418.png" width="400" /></a></div><br /><div>Y por último en la línea 0046562B pregunta si es menor a 10000</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgwrEs-3AjhxnlTEyB0ZrbVO-tO1l_9SC0Rcw77Ec13A52fF9H4QJsEIV04XcE2pjtfb1uMq2y9tNPFHbfKCRJ1UePZms1I_Hjc9gLlFknmKjJbq6jaMVoz6OMaANluj-HZKDHQS-_x0EW47Y9Tzq0GapRD1UFIs5xQfC9uUDXXeofGSzcG_qTRWjFCU0/s1919/Captura%20de%20pantalla%202026-10-27%20191643.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="692" data-original-width="1919" height="144" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgwrEs-3AjhxnlTEyB0ZrbVO-tO1l_9SC0Rcw77Ec13A52fF9H4QJsEIV04XcE2pjtfb1uMq2y9tNPFHbfKCRJ1UePZms1I_Hjc9gLlFknmKjJbq6jaMVoz6OMaANluj-HZKDHQS-_x0EW47Y9Tzq0GapRD1UFIs5xQfC9uUDXXeofGSzcG_qTRWjFCU0/w400-h144/Captura%20de%20pantalla%202026-10-27%20191643.png" width="400" /></a></div><br /><div>Bueno y si todo sale bien este es el mensaje que muestra</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgx4AjlsIoEVm90g5C1b3rUjYUqUNxtiSGXGsEaJmdH88tSlfSk-40Aw61SQEZl4IlQCgxn_TFLohOYMy9XpP4ReKStK2Z4zz-wqhKRqanLDeWF32wQIoMilFYyBWpCCyeO4mLove2RTumbFxVPejCUCutEVVgHQRkx6MMZsxeKrDHM5-PojV5k24DiQhE/s328/Captura%20de%20pantalla%202026-10-27%20191810.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="175" data-original-width="328" height="171" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgx4AjlsIoEVm90g5C1b3rUjYUqUNxtiSGXGsEaJmdH88tSlfSk-40Aw61SQEZl4IlQCgxn_TFLohOYMy9XpP4ReKStK2Z4zz-wqhKRqanLDeWF32wQIoMilFYyBWpCCyeO4mLove2RTumbFxVPejCUCutEVVgHQRkx6MMZsxeKrDHM5-PojV5k24DiQhE/s320/Captura%20de%20pantalla%202026-10-27%20191810.png" width="320" /></a></div><br /><div>Ahora les dejo el generador de claves o keygen... Solo copean y pegan en el bloc de notas como "genera.html"</div><div><br /></div><div>


<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Keygen Reto KeyFileMe#01 by deurus ...:::Flamer:::...&lt;/title&gt;
&lt;/head&gt;
&lt;body bgcolor="black"&gt;
&lt;center&gt;
&lt;marquee style="font-size:30;color:yellow;"&gt;Keygen Reto KeyFileMe#01 by deurus ...:::Flamer:::...&lt;/marquee&gt;&lt;br&gt;&lt;br&gt;
&lt;label style="color:white;"&gt;Serial:&lt;/label&gt;
&lt;input type="text" id="pass" size='80' style="background-color:Gray;color:white;text-align:center;"&gt;
&lt;input type="button" value="Copy" onclick="copiar()"&gt;&lt;br&gt;&lt;br&gt;
&lt;input type="button"  value="Generar" onclick="genera()"&gt;
&lt;input type="button" value="Descargar" onclick="descarga()"&gt;
&lt;/center&gt;
&lt;script&gt;
function copiar() 
{
   let c=document.getElementById('pass'); 
   navigator.clipboard.writeText(c.value);
}
//==================================================================================
function genera()
{ 
   let fecha=new Date();
   let dia=fecha.getDate();
   let mes=fecha.getMonth() + 1;
   let p3,p1,s1,s2;
   
   [s1,s2]=busca1(mes);
   p1=s2;
   p3=s1;
   
   document.getElementById("pass").value=s2.toString() + aleatorio() + s1.toString() + aleatorio();  
}
//==================================================================================
function busca2(r1,r2,d)
{
   let p,x=9000;
   for(x=9000;x&lt;50000;x++)
   {
      p=x;
      p=p ^ 34256;
      p=p % r1;
      p=(p ^ d) + r2;
     if(p&gt;9000 &amp;&amp; p&lt;10000)
	 return x;
   }
   return -1;
}
//==================================================================================
function aleatorio()
{
   let r=parseInt(Math.random() * (99999 - 11111) + 11111);
   return r.toString();
}
//==================================================================================
function busca1(m)
{
   let x=65000,p,r1,r2,y;
   do
   {
      do 
      {
         x++;
	 p=x;
         p=p ^ 65798;
	 r2=p;
	 p=p &lt;&lt; 3;
	 p=p ^ m;
	 r1=p;
      }while(p&gt;65000)
     y=busca2(r1,r2,m);
   }while(y==-1);
   
   return [x,y];
}
function descarga()
{
   const a = document.createElement('a');
   a.href = 'data:text/plain;charset=utf-8,' + encodeURIComponent(document.getElementById("pass").value);
   a.download = 'key.txt';
   a.click();  
}
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre></div>







</div><div><br /></div><div>Aquí una imagen</div><div><br /></div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiXT5mtx6LqoL9kEqEkMlqggq5eo630ejrCLjKHQvKw9G9SAIn02rpXgYXTAmSUxv-2s40Qq0TC0xuTZMWFSle3JElUmUWN3HlIfQCdYbVWuKoKDCW_UfZS-iT1t4hc3rrbyrkluK4lWu0BtleIVCT1WfnQtF3t3ImYDDrnunWMksipj_2zhJG5jSdccTw/s1020/Captura%20de%20pantalla%202026-10-27%20192131.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="188" data-original-width="1020" height="74" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiXT5mtx6LqoL9kEqEkMlqggq5eo630ejrCLjKHQvKw9G9SAIn02rpXgYXTAmSUxv-2s40Qq0TC0xuTZMWFSle3JElUmUWN3HlIfQCdYbVWuKoKDCW_UfZS-iT1t4hc3rrbyrkluK4lWu0BtleIVCT1WfnQtF3t3ImYDDrnunWMksipj_2zhJG5jSdccTw/w400-h74/Captura%20de%20pantalla%202026-10-27%20192131.png" width="400" /></a></div><div><br /></div>Bueno amigos creo que eso es todo espero les haya gustado saludos Flamer</div><div><br /></div>