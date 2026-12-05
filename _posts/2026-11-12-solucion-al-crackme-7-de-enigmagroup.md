---
layout: post
title: "Solucion al Crackme 7 De Enigmagroup"
date: 2026-11-12
---

<div>Hola amigos hoy veremos el crackme 7 de enigmagroup, este es un poco más complicado, ya que es más dificil por donde atacar, ya que al principio yo no le hallaba por donde entrar, ya que no muestra en los string el mensaje correcto, pero bueno yo los guiaré por donde primero lo abrimos con el x32dbg y buscamos en las string y vemos esto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjEN8i7u-FmhE2xXl4c80Ij8e93CVrNjtG7I8zgCEqC0gcEpfIgDUtt5Sq9CREhjeuKmrjMQTs8xbnbuJV-oJ4WNTuGipUkr5TOfOd8rKd86Q3bN5hdwSHssnVbnJpbOFAFBHQYEb6w1NOI2TzSK_5hl25evesK5hF9xfxCfom__nPgTe9xTQ_FV3GI02U/s899/Captura%20de%20pantalla%202026-11-12%20060135.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="301" data-original-width="899" height="134" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjEN8i7u-FmhE2xXl4c80Ij8e93CVrNjtG7I8zgCEqC0gcEpfIgDUtt5Sq9CREhjeuKmrjMQTs8xbnbuJV-oJ4WNTuGipUkr5TOfOd8rKd86Q3bN5hdwSHssnVbnJpbOFAFBHQYEb6w1NOI2TzSK_5hl25evesK5hF9xfxCfom__nPgTe9xTQ_FV3GI02U/w400-h134/Captura%20de%20pantalla%202026-11-12%20060135.png" width="400" /></a></div><br /><div>Vemos la palabra PAUSE que es la que nos guiara al mensaje correcto o incorrecto así que le damos doble clic y nos lleva a esta zona</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhYvwEyNnwNVS6sj0G5NsSuKZyrHPkBJ_fZwl3QnptUX9WYcr2xJ32STmZSMUjAIVTvGu5d5a_BPKiBPeXJHvIUsDkhbeDC1a4Yn1AeLVkQXWg5B6lo7-jthrhf8UwPlYMVlIXWdlIw4M5qVLtWxPncim1VBYVBl5OzMUNNkyS1ElJQT-nA9rghyphenhyphenKty9WI/s1373/Captura%20de%20pantalla%202026-11-12%20060320.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="752" data-original-width="1373" height="219" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhYvwEyNnwNVS6sj0G5NsSuKZyrHPkBJ_fZwl3QnptUX9WYcr2xJ32STmZSMUjAIVTvGu5d5a_BPKiBPeXJHvIUsDkhbeDC1a4Yn1AeLVkQXWg5B6lo7-jthrhf8UwPlYMVlIXWdlIw4M5qVLtWxPncim1VBYVBl5OzMUNNkyS1ElJQT-nA9rghyphenhyphenKty9WI/w400-h219/Captura%20de%20pantalla%202026-11-12%20060320.png" width="400" /></a></div><br /><div>Yo puse un breakpoint en ese último CALL antes de que se ejecute el PAUSE y entraremos a el con F7 para eso primero lo ejecutamos con F9 y se detiene justo donde le indicamos y nos vamos traceando con F7&nbsp; y nos pide que ingresemos el serial en la línea 00401AD8 asi que ingresamos como serial "polomones" y presionamos enter</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhon5NqO28HC_mrg3ku52-YajWt-HevwueuqVFj5jPYG-kIBf7vIWO1vYE55uQrByFr9fEs5-AeCg8PQURswcO7usJmnn0z8fE8W5O7JcpjQo4z-VzQWsryIdQowFPBqi0bRtJZz4LYliLzLN04O5h7Kqr7SZjadwmJFk4Uvg2lu3F6mXIsQsWHF6lM3fQ/s512/Captura%20de%20pantalla%202026-11-12%20060840.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="215" data-original-width="512" height="168" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhon5NqO28HC_mrg3ku52-YajWt-HevwueuqVFj5jPYG-kIBf7vIWO1vYE55uQrByFr9fEs5-AeCg8PQURswcO7usJmnn0z8fE8W5O7JcpjQo4z-VzQWsryIdQowFPBqi0bRtJZz4LYliLzLN04O5h7Kqr7SZjadwmJFk4Uvg2lu3F6mXIsQsWHF6lM3fQ/w400-h168/Captura%20de%20pantalla%202026-11-12%20060840.png" width="400" /></a></div><br /><div>Seguimos traceando y entraremos en el CALL 00401AE7 con F7, si se preguntan como encontré el camino al serial es porque yo ya anduve traceando con F7 cada CALL bueno seguimos no manda a esta zona</div><div>&nbsp;<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg2ulgDF__z9tMICEzGItlllY4HTL6mO86JfB5rbH7nsB_o-2XAftUoupzc4XvawQB2Jh-3Wp06luXCBi-MtxtY8Ez15UayX9WBw7Mp8nxtjTa0WmL25njnlS04DKYeyU6X-fRo2KAgf3U66dmqVPIDmb4LAf8YR4GrzXSZ9d62vAmEF2m_XrZOR9Uvq7I/s1213/Captura%20de%20pantalla%202026-11-12%20061616.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="324" data-original-width="1213" height="106" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg2ulgDF__z9tMICEzGItlllY4HTL6mO86JfB5rbH7nsB_o-2XAftUoupzc4XvawQB2Jh-3Wp06luXCBi-MtxtY8Ez15UayX9WBw7Mp8nxtjTa0WmL25njnlS04DKYeyU6X-fRo2KAgf3U66dmqVPIDmb4LAf8YR4GrzXSZ9d62vAmEF2m_XrZOR9Uvq7I/w400-h106/Captura%20de%20pantalla%202026-11-12%20061616.png" width="400" /></a></div><br /></div><div>Entramos al CALL de la línea 00401BE8 y nos muestra el esto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgi4AAyFmWk5fDPasNaopzET74fDfh3-ZwYHTJoyDcqGBeSS6tiYd7IL2bNtGQG6aGWdaR9tUPIh9k4_Gc5BmEUUaV3tCL0cR1zyos5T8n_VbbAYww_dN4YeYmTFO6Otyd4FlwXtPJcLQE3WLMUkJfvE5w0dd9BeczxVfOeYTtzmYYX_5-xS6OHx2_nwUU/s1159/Captura%20de%20pantalla%202026-11-12%20061855.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="443" data-original-width="1159" height="153" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgi4AAyFmWk5fDPasNaopzET74fDfh3-ZwYHTJoyDcqGBeSS6tiYd7IL2bNtGQG6aGWdaR9tUPIh9k4_Gc5BmEUUaV3tCL0cR1zyos5T8n_VbbAYww_dN4YeYmTFO6Otyd4FlwXtPJcLQE3WLMUkJfvE5w0dd9BeczxVfOeYTtzmYYX_5-xS6OHx2_nwUU/w400-h153/Captura%20de%20pantalla%202026-11-12%20061855.png" width="400" /></a></div><br /><div>Lo que hace esa función es que recorre el serial que ingresamos y al final pregunta si es mayor o igual a 6, ya que antes de llegar a preguntar eso pregunta si es mayor a 5 en la línea 00401C47 y si es menor el salto JG se cumple, esto nos lleva a concluir que el serial tiene que ser mayor a 5 digitos o mejor dicho mayor o igual a 6, así que salimos de ese CALL&nbsp; y nos vamos traceando con F8 y nos encontramos con un salto JG el de la línea 00401BF2 y se cumple la condición así que seguimos.... no salta, ya que si el serial fuera menor o igual a 5 nos rebota, así que entramos y seguimos hasta la línea 00401BFA que es un CALL y entraremos con F7</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjqK-4cto68SK4DfW9OUmrJxXHPzUpbmhM1qXFaSn_MQXx96PW8dP7lZp_p1NMWjsy3f6u9EVEIpT_V_PdKgqpNS2Wx93UOhhJK-sfN0-eOifXTydneJEfG7COcbEaDTnaPtBiAKksae2WpA1GpJh_Yl_tmlv9yKnjDmo2gmkr_44fcHCdMKBlyD-khwWg/s1183/Captura%20de%20pantalla%202026-11-12%20063200.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="764" data-original-width="1183" height="259" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjqK-4cto68SK4DfW9OUmrJxXHPzUpbmhM1qXFaSn_MQXx96PW8dP7lZp_p1NMWjsy3f6u9EVEIpT_V_PdKgqpNS2Wx93UOhhJK-sfN0-eOifXTydneJEfG7COcbEaDTnaPtBiAKksae2WpA1GpJh_Yl_tmlv9yKnjDmo2gmkr_44fcHCdMKBlyD-khwWg/w400-h259/Captura%20de%20pantalla%202026-11-12%20063200.png" width="400" /></a></div><br /><div>Y llegamos hasta la línea 00401CA1 donde toma el primer dígito que es "p" que vale 70 en hexadecimal y le resta 60 en hexadecimal y aguarda el resultado en memoria después brinca al segundo y lo suma con el resultado anterior para después restarle 60 de nuevo aquí la foto</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjZnFbPFpDsb9-6aw2u99spHRJeawN3MybD_bJi61hUgIlvigcHGzujI12Qqv2S3xiWw6Zf8XFwDNdiI34_lBoiQDE_RaHOq4zGLpQzhQKKYdFERRKZUTyWLLbPafib7-D0ezjhD73kG2i8nEN-c01d5ruWVOp9HTPCJFuRZknUY6Lqru3td8xllkVXny4/s1231/Captura%20de%20pantalla%202026-11-12%20063854.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="592" data-original-width="1231" height="193" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjZnFbPFpDsb9-6aw2u99spHRJeawN3MybD_bJi61hUgIlvigcHGzujI12Qqv2S3xiWw6Zf8XFwDNdiI34_lBoiQDE_RaHOq4zGLpQzhQKKYdFERRKZUTyWLLbPafib7-D0ezjhD73kG2i8nEN-c01d5ruWVOp9HTPCJFuRZknUY6Lqru3td8xllkVXny4/w400-h193/Captura%20de%20pantalla%202026-11-12%20063854.png" width="400" /></a></div><br /><div>El resultado de esto tiene que dar 2C que en decimal es 44, bueno parece que encontramos la segunda condición, ya que la primera era que tenía que ser mayor a 5 dígitos, así que salimos de ese CALL y nos dirigimos a la línea</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgRUfBAWYjFQZefoT_UN7nmjj77PTluZZ5hlRpJzlS4QGJpaX0k1xhyf39iyXeuqeJb7tVwoxW6Sx7fyAHQuVROXXd09C_Zw5kUBZQ5SFnXqUkCvp1SLhhHrEuaYuOyOhjQHF3_DScoatRQojd5Wzh4DLAwoKnB3w2LrkYq2Uz9hYfuXBnLsk3BuAwM0A8/s1726/Captura%20de%20pantalla%202026-11-12%20064327.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="767" data-original-width="1726" height="178" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgRUfBAWYjFQZefoT_UN7nmjj77PTluZZ5hlRpJzlS4QGJpaX0k1xhyf39iyXeuqeJb7tVwoxW6Sx7fyAHQuVROXXd09C_Zw5kUBZQ5SFnXqUkCvp1SLhhHrEuaYuOyOhjQHF3_DScoatRQojd5Wzh4DLAwoKnB3w2LrkYq2Uz9hYfuXBnLsk3BuAwM0A8/w400-h178/Captura%20de%20pantalla%202026-11-12%20064327.png" width="400" /></a></div><br /><div>Así como dice la imagen presionamos la bandera ZF para que sea cero y entrar al siguiente CALL y nos lleva hasta aquí</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQ7Lz_cKhHJAmwK16N1kdqNTm1vtlDFJzujW2YFIOIzZxfbDI_fssBmKros1lr-udqQd5MTiW_2XGsFre11aiVhC7USh4Uzx4lG2YrHUxfC_TRM7L8VJn1m6O-QQwoVZLer9l7mvC9042umfl4Nh-Q1nQrhZpPS1MYS5UmHouuo0qwVG2OZJ4l4QzNQUg/s1647/Captura%20de%20pantalla%202026-11-12%20064753.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="766" data-original-width="1647" height="186" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQ7Lz_cKhHJAmwK16N1kdqNTm1vtlDFJzujW2YFIOIzZxfbDI_fssBmKros1lr-udqQd5MTiW_2XGsFre11aiVhC7USh4Uzx4lG2YrHUxfC_TRM7L8VJn1m6O-QQwoVZLer9l7mvC9042umfl4Nh-Q1nQrhZpPS1MYS5UmHouuo0qwVG2OZJ4l4QzNQUg/w400-h186/Captura%20de%20pantalla%202026-11-12%20064753.png" width="400" /></a></div><br /><div>Como dice toma el primer dígito le resta 60 en hexadecimal y después lo multiplica por el resultado anterior al principio es 1, luego toma el segundo le resta 60 y lo multiplica por el resultado anterior y así sucesivamente y el resultado tiene que ser 3F48 que en decimal es 16200 así que salimos de ese CALL y vemos que es el último....así que ya sabemos las condiciones para crear nuestro keygen yo le pedí a chatgpt que me hiciera un programa por fuerza bruta para encontrar un serial y me dio este</div><div>




<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">let cadena = "abcdefghijklmnopqrstuvwxyz";
let objetivo1 = 44, objetivo2 = 16200;

function buscar(pos, suma1, suma2, clave)
{
    if(pos == 8)
    {
        if(suma1 == objetivo1 &amp;&amp; suma2 == objetivo2)
        {
            console.log("La contraseña es: " + clave);
        }
        return;
    }
    for(let x = 0; x &lt; cadena.length; x++)
    {
        let digi = x + 1;

        if(suma1 + digi &gt; objetivo1) continue;
        if(objetivo2 % (suma2 * digi) != 0) continue;

        buscar(pos + 1, suma1 + digi, suma2 * digi, clave + cadena[x]);
    }
}
buscar(0, 0, 1, "");
</code></pre></div>









</div><div><br /></div><div><br /></div><div>Pero no seme hizo que dejaba varias claves sin dar así que yo hice el mío con ciclos for anidados este</div><div>






<div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">let c=new Array(8);
let x1,x2,x3,x4,x5,x6,x7,x8;

for(x1=97;x1&lt;=122;x1++)
{	
   for(x2=97;x2&lt;=122;x2++)
   {	
      for(x3=97;x3&lt;=122;x3++)
      {	
         for(x4=97;x4&lt;=122;x4++)
         {	
            for(x5=97;x5&lt;=122;x5++)
            {	
               for(x6=97;x6&lt;=122;x6++)
               {	
                  for(x7=97;x7&lt;=122;x7++)
                  {	
                     for(x8=97;x8&lt;=122;x8++)
                     {	
                        c[0]=x1;
			c[1]=x2;
			c[2]=x3;
			c[3]=x4;
			c[4]=x5;
			c[5]=x6;
			c[6]=x7;
			c[7]=x8;
			busca(c);
                     }  
                  }  
               }  
            }
         }
      }
   }
}

function busca(clave)
{
   let x,suma1=0,suma2=1;
   
   for(x=0;x&lt;clave.length;x++)
   {
      suma1 += clave[x] - 96;
      suma2 = (clave[x] - 96) * suma2;
   }

   if(suma1 == 44 &amp;&amp; suma2 == 16200)
   {
      console.log("La contraseña es: " + String.fromCharCode(clave[0])+String.fromCharCode(clave[1])+String.fromCharCode(clave[2])+String.fromCharCode(clave[3])+String.fromCharCode(clave[4])+String.fromCharCode(clave[5])+String.fromCharCode(clave[6])+String.fromCharCode(clave[7]),);
   } 
}
</code></pre></div>








</div><div><br /></div><div>Para probarlos solo copean, pegan en bloc de notas y lo aguardan como "fuerzabruta.js" y lo ejecutan con node si no tienen node lo bajan e instalan aquí les hice un tutorial</div><div><br /></div><div><a href="https://elblogdeflamer.blogspot.com/2026/10/instalar-nodejs-en-windows.html">https://elblogdeflamer.blogspot.com/2026/10/instalar-nodejs-en-windows.html</a><br /></div><div><br /></div><div>Para ejecutarlo ponemos así</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh1qOQi_alctsIyQ0UfE2syOmZnXcYWqSNHtSzQ78JrNSiXndfGUrIxMYvtpy7Y0BVJ-WXLSq4A7_RNc-TOkhUCWsyozT2CbCQV7sR4asVSwmrLkis-DdQ6kgZ3917-lyMng3tljz30A8xEKLZbU-AlYYktZ1GOem_kDplYGg_-dVrNfvzvUqIqf9lpW7s/s671/Captura%20de%20pantalla%202026-11-12%20070339.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="274" data-original-width="671" height="131" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh1qOQi_alctsIyQ0UfE2syOmZnXcYWqSNHtSzQ78JrNSiXndfGUrIxMYvtpy7Y0BVJ-WXLSq4A7_RNc-TOkhUCWsyozT2CbCQV7sR4asVSwmrLkis-DdQ6kgZ3917-lyMng3tljz30A8xEKLZbU-AlYYktZ1GOem_kDplYGg_-dVrNfvzvUqIqf9lpW7s/s320/Captura%20de%20pantalla%202026-11-12%20070339.png" width="320" /></a></div><br /><div>Nota: para la foto yo probare mi código esto nos muestra</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgux05Za8wRxG18UiTZr4tZHY0KuhesAxe8DGbpbtL0VLh3e33Ib0hWTbsVP-e4OMfwY1SWP2R87ldkYQFO8ShunEWVYq62gpGUv3MUFVKXl4a2N7hkfFwF3XmmTemr-ByUdeVT4OYt9zaZnNxloi8je9VA7E3L880fOsIEKwMnRZANzWtqUZPYRrxDeNU/s779/Captura%20de%20pantalla%202026-11-12%20070449.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="622" data-original-width="779" height="256" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgux05Za8wRxG18UiTZr4tZHY0KuhesAxe8DGbpbtL0VLh3e33Ib0hWTbsVP-e4OMfwY1SWP2R87ldkYQFO8ShunEWVYq62gpGUv3MUFVKXl4a2N7hkfFwF3XmmTemr-ByUdeVT4OYt9zaZnNxloi8je9VA7E3L880fOsIEKwMnRZANzWtqUZPYRrxDeNU/s320/Captura%20de%20pantalla%202026-11-12%20070449.png" width="320" /></a></div><br /><div>Así que copiamos cualquier clave como esta "aajocdai" y nos arroja esto en el crackme</div><div><br /></div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBdp0zbLZ4Nq6a11rHW28g_-nhYzysLkvNrFrhJ-vSV3x8JhDMZeR7JdSd_MFMTTYirtzb1BwLR9hrKLPF_c7KUTmOunHaPKZzcfgO55DkRxt97ZE7K07TwpdOEL1ywSNy-q-f8HEjF5z1LOmB3w7UymMxM7HnpEiKdMOa-fSQiRcQd5KrqxO4IZdGN6w/s532/Captura%20de%20pantalla%202026-11-12%20070607.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="220" data-original-width="532" height="132" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBdp0zbLZ4Nq6a11rHW28g_-nhYzysLkvNrFrhJ-vSV3x8JhDMZeR7JdSd_MFMTTYirtzb1BwLR9hrKLPF_c7KUTmOunHaPKZzcfgO55DkRxt97ZE7K07TwpdOEL1ywSNy-q-f8HEjF5z1LOmB3w7UymMxM7HnpEiKdMOa-fSQiRcQd5KrqxO4IZdGN6w/s320/Captura%20de%20pantalla%202026-11-12%20070607.png" width="320" /></a></div><br /><div>Bueno amigos creo que eso es todo espero les haya gustado saludos Flamer...A una coda que se me estaba olvidando, si se preguntan por qué solo minúsculas y no incluir números o mayúsculas es porque al restar 60 que es 96 en decimal es porque si lo hacía iba a dar números negativos</div>