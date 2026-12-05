---
layout: post
title: "Solucion al Crackme De Devast8a"
date: 2026-11-08
---

<p>Hola amigos hoy veremos el crackme de devast8a este fue publicado en crackmes.de en&nbsp; 23. Dec, 2008 aquí una foto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7aSXOVtrgXFQMsIl6EMqmauT2syExVRVXTDKZL7pNJXO9uD99Suy0YtMwacZSHfnExkErUwEokUAkz4YB6rSx0306VHotRmmuHk_OR41yJh02PqnTaIHON9FsHRdwG4fsxwYcumTmCvOUo4HT6BeDjVxvJsq3eqs_gwuuyoBHczdm03wThA3G0XaVCfM/s783/Captura%20de%20pantalla%202026-11-08%20131916.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="408" data-original-width="783" height="209" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7aSXOVtrgXFQMsIl6EMqmauT2syExVRVXTDKZL7pNJXO9uD99Suy0YtMwacZSHfnExkErUwEokUAkz4YB6rSx0306VHotRmmuHk_OR41yJh02PqnTaIHON9FsHRdwG4fsxwYcumTmCvOUo4HT6BeDjVxvJsq3eqs_gwuuyoBHczdm03wThA3G0XaVCfM/w400-h209/Captura%20de%20pantalla%202026-11-08%20131916.png" width="400" /></a></div><br /><p>Como podemos ver parece que la clave tiene 55 dígitos, así que lo abrimos con el x32dbg y nos vamos a los string y nos muestra esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxiJ5vWeClrSwcjR1hfnh0vTvf6H7T1CjXGupxC0lX9QA2nMoKxB0wsBh_s8YhgtkM6ILjl18Lew8EB7T5-DZ2dfTpc2NRHRckChIfXOCFE1iPTN9uKMT5PAu2ijKjUyQ0eANud848IYt_RDjk3fTXyms2GcgFwk5YTdLxnMZw_-e7Ougvf1aIYI0yJyQ/s1050/Captura%20de%20pantalla%202026-11-08%20132156.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="327" data-original-width="1050" height="125" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgxiJ5vWeClrSwcjR1hfnh0vTvf6H7T1CjXGupxC0lX9QA2nMoKxB0wsBh_s8YhgtkM6ILjl18Lew8EB7T5-DZ2dfTpc2NRHRckChIfXOCFE1iPTN9uKMT5PAu2ijKjUyQ0eANud848IYt_RDjk3fTXyms2GcgFwk5YTdLxnMZw_-e7Ougvf1aIYI0yJyQ/w400-h125/Captura%20de%20pantalla%202026-11-08%20132156.png" width="400" /></a></div><br /><p>Y hay podemos ver el mensaje correcto así que damos clic en él y nos lleva a esta zona</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEid7Gdqox0USMTTl9X7wZVwPpH_sfvzEL7cBWyQjRhFRKO83pnIFHEbND8vWNHaC4Vqh2XYX85AIbtdDp8gaG8TIhHBk1NMrUekO-mcvq2I6Rtht_mgNwlnx-UiwMRULC-O_gSEfWEvXgiU0rmJAz1fQ0eQ9kbGE15c66wjckHPNtUyEzPxn1qwQeazZD4/s1425/Captura%20de%20pantalla%202026-11-08%20132344.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="796" data-original-width="1425" height="224" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEid7Gdqox0USMTTl9X7wZVwPpH_sfvzEL7cBWyQjRhFRKO83pnIFHEbND8vWNHaC4Vqh2XYX85AIbtdDp8gaG8TIhHBk1NMrUekO-mcvq2I6Rtht_mgNwlnx-UiwMRULC-O_gSEfWEvXgiU0rmJAz1fQ0eQ9kbGE15c66wjckHPNtUyEzPxn1qwQeazZD4/w400-h224/Captura%20de%20pantalla%202026-11-08%20132344.png" width="400" /></a></div><br /><p>Así que ponemos un breakpoint cerca de esa zona como lo muestra la imagen para después ejecutarlo con F9 y poner como serial "123456" y nos detenemos donde le indicamos, acto seguido nos vamos traceando con F8 y pasando el xor de la línea 00A81143 damos clic derecho a la dirección así como en la imagen</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhMMeVurq-FxGeyhtmw1XuUBmEbAiTBYEfjh8jqhYLEH-oofaw0TFL0g80BCeOQHlp0Zk7K76j2DS638DACBi2gc-5laH5ogSXW4Elrq0rgfW5qx1CjzILt-Vqif7Ayd79pFxgzr3URRk8nrBjE_glnAbze97iBNL2pF1D57wARF4KG3zyfXg80fXe8mUs/s761/Captura%20de%20pantalla%202026-11-08%20133314.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="761" data-original-width="696" height="320" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhMMeVurq-FxGeyhtmw1XuUBmEbAiTBYEfjh8jqhYLEH-oofaw0TFL0g80BCeOQHlp0Zk7K76j2DS638DACBi2gc-5laH5ogSXW4Elrq0rgfW5qx1CjzILt-Vqif7Ayd79pFxgzr3URRk8nrBjE_glnAbze97iBNL2pF1D57wARF4KG3zyfXg80fXe8mUs/s320/Captura%20de%20pantalla%202026-11-08%20133314.png" width="293" /></a></div><br /><p>Y vemos lo siguiente en el DUMP&nbsp;</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjYzLN04hQEpQ5FTGtFEAmW7zkFoJwbc_rdPSW4YCmh6x9AuZTlo_1kPToTH2GvDuoX3csNPkOS_LBMhn7wY8R7vOaJUaA2vsGtr76qwHrDPeadkz9XQ1oilGvlghDVfcvdzVtXzDb4VbVKFEHdZ0a5asQxZCLEMoC8BwvLVWC3DaaM210Rs0o8zyOd10I/s1146/Captura%20de%20pantalla%202026-11-08%20133518.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="795" data-original-width="1146" height="222" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjYzLN04hQEpQ5FTGtFEAmW7zkFoJwbc_rdPSW4YCmh6x9AuZTlo_1kPToTH2GvDuoX3csNPkOS_LBMhn7wY8R7vOaJUaA2vsGtr76qwHrDPeadkz9XQ1oilGvlghDVfcvdzVtXzDb4VbVKFEHdZ0a5asQxZCLEMoC8BwvLVWC3DaaM210Rs0o8zyOd10I/s320/Captura%20de%20pantalla%202026-11-08%20133518.png" width="320" /></a></div><br /><p>Acto seguido si seguimos traceando con F8 y al pararnos en la dirección 00A81147 vemos que los datos que están en el DUMP van cambiando así que seguimos para ver qué valor queda aquí les muestro lo que queda</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUhsclkXC2LfEJG380XiStUF5S0wAjfVoBTtnSkR0R1vCLBy4jZgfFPBa7Ok_bQHaxBemIFG96pFIcyW165u1Ni442-KpNyktKCymB3JEM_ODhf1VUreevoy48ZGOZ1K4DUKqNpueBHGBnSrajQ6n99z0ikYuKf8ti6oanKBKvWUmv6BZS15_36KtBJag/s1194/Captura%20de%20pantalla%202026-11-08%20133817.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="751" data-original-width="1194" height="251" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUhsclkXC2LfEJG380XiStUF5S0wAjfVoBTtnSkR0R1vCLBy4jZgfFPBa7Ok_bQHaxBemIFG96pFIcyW165u1Ni442-KpNyktKCymB3JEM_ODhf1VUreevoy48ZGOZ1K4DUKqNpueBHGBnSrajQ6n99z0ikYuKf8ti6oanKBKvWUmv6BZS15_36KtBJag/w400-h251/Captura%20de%20pantalla%202026-11-08%20133817.png" width="400" /></a></div><br /><p>Hay podemos ver la frase que se formó es "Waxing my car will not result in expert karate training" y si seguimos traceando en la línea 00A81156 vemos que compara el primer dígito del serial que ingrese que es "123456" así que no queda duda el serial es la frase de arriba así que lo reiniciamos y la ingresamos</p><p>y nos muestra esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEglhneeLRqBehmhnaxItF3Z2CekHiBlVVdP0CyGlUbqCnUw-smIuey0kO4YL1CQmdKpYPgMSt81r4Gv1hbZFS_r5C0c3Lzri-KukPtmx9JGtUe5IQ8QlMwfdGowDZsSbijl3IYbawsDC1ptkdbE4haoOd3ajhf9LsiNLgfx2ZEkenoVsNvbd-sNEaBQunY/s937/Captura%20de%20pantalla%202026-11-08%20134534.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="308" data-original-width="937" height="131" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEglhneeLRqBehmhnaxItF3Z2CekHiBlVVdP0CyGlUbqCnUw-smIuey0kO4YL1CQmdKpYPgMSt81r4Gv1hbZFS_r5C0c3Lzri-KukPtmx9JGtUe5IQ8QlMwfdGowDZsSbijl3IYbawsDC1ptkdbE4haoOd3ajhf9LsiNLgfx2ZEkenoVsNvbd-sNEaBQunY/w400-h131/Captura%20de%20pantalla%202026-11-08%20134534.png" width="400" /></a></div><div><br /></div>Por otra parte, también lo probé con IDA pro y el código que me muestra es este<div><br /></div><div>
  
  
  
  
  <div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">int __cdecl main(int argc, const char **argv, const char **envp)
{
  int i; // eax
  char v5[56]; // [esp+4h] [ebp-BCh] BYREF
  char v6[128]; // [esp+3Ch] [ebp-84h] BYREF

  v5[0] = 45;
  v5[1] = 27;
  v5[2] = 2;
  v5[3] = 19;
  v5[4] = 20;
  v5[5] = 29;
  v5[6] = 90;
  v5[7] = 23;
  v5[8] = 3;
  v5[9] = 90;
  v5[10] = 25;
  v5[11] = 27;
  v5[12] = 8;
  v5[13] = 90;
  v5[14] = 13;
  v5[15] = 19;
  v5[16] = 22;
  v5[17] = 22;
  v5[18] = 90;
  v5[19] = 20;
  v5[20] = 21;
  v5[21] = 14;
  v5[22] = 90;
  v5[23] = 8;
  v5[24] = 31;
  v5[25] = 9;
  v5[26] = 15;
  v5[27] = 22;
  v5[28] = 14;
  v5[29] = 90;
  v5[30] = 19;
  v5[31] = 20;
  v5[32] = 90;
  v5[33] = 31;
  v5[34] = 2;
  v5[35] = 10;
  v5[36] = 31;
  v5[37] = 8;
  v5[38] = 14;
  v5[39] = 90;
  v5[40] = 17;
  v5[41] = 27;
  v5[42] = 8;
  v5[43] = 27;
  v5[44] = 14;
  v5[45] = 31;
  v5[46] = 90;
  v5[47] = 14;
  v5[48] = 8;
  v5[49] = 27;
  v5[50] = 19;
  v5[51] = 20;
  v5[52] = 19;
  v5[53] = 20;
  v5[54] = 29;
  v5[55] = 0;
  printf(Format: "HINT: The password is %d letters long\n", 55);
  printf(Format: "Enter Password: ");
  gets(a1: v6);
  for ( i = 0; i &lt; 55; ++i )
    v5[i] ^= 0x7Au;
  if ( !strcmp(v6, v5) )
    printf(Format: "Congrats you have got the password\n");
  else
    printf(Format: "Sorry, The password was incorrect\n");
  system(Command: "pause");
  return 0;
}
</code></pre></div>
  
  
  
  
  <br /><p>Bueno creo que eso es todo saludos Flamer</p></div>