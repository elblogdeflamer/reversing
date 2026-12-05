---
layout: page
title: "codigos privados"
permalink: /codigos-privados/
---

<br />
<br />
<div style="text-align: center;">
<span style="color: blue; font-size: large;">Código&nbsp;del crackme roca</span></div>
<br />
<br />
<pre class="brush:cpp">#include&lt;iostream&gt; 

#include &lt;windows.h&gt;
using namespace std; 
    
main()
{
   string clave,msg="";
   int valor=0,a=0,b=0;
   
   system("title Crackme_La_Roca");
   cout&lt;&lt;"Autor---&gt;Flamer-----------&gt;Blog  http://elblogdeflamer.blogspot.com/"&lt;&lt;endl&lt;&lt;endl&lt;&lt;"Trata De Sacar Un Serial Valido, No Vale Parchar"&lt;&lt;endl&lt;&lt;endl; 
   cout&lt;&lt;"Ingresa La Password: ";
   cin&gt;&gt;clave;
   if(clave.length()==10)
   {   
      a=clave[1];
      b=clave[5];
      if(a&gt;53 &amp;&amp; b&lt;54)
      {
        valor=int(clave[0]) + int(clave[4]);
        valor=valor-96;
        if(valor&gt;8)
        {
         valor=int(clave[0]) + int(clave[2]) + int(clave[4]);
         valor=(valor - 144)%10;
         a=int(clave[3]) - 48;
         if(valor==a)
         {
          valor=clave[6] + clave[7] + clave[8];
          valor=(valor - 107) % 11;
          a=int(clave[9]) - 48;
    if(valor==a)
    {
     msg="Felisidades Lo Has Logrado La Clave Es Correcta";
       }
    else
    {
     msg="Clave incorrecta....Vuelve a Intentarlo";
    }    
         
   }
   else
   {
    msg="Clave incorrecta....Vuelve a Intentarlo";
   }
   }
   else
   {
      msg="Clave incorrecta....Vuelve a Intentarlo";
   }
   }
   else
   {
      msg="Clave incorrecta....Vuelve a Intentarlo";
   }
   }
   else
   {
      msg="Clave incorrecta....Vuelve a Intentarlo";
   }
   cout&lt;&lt;endl&lt;&lt;endl&lt;&lt;msg&lt;&lt;endl&lt;&lt;endl&lt;&lt;endl;
   MessageBox(NULL, msg.c_str(), "Aviso",0);
 return 0; 
}
</pre>
<br />
<br />
<br />
<br />
<span style="color: blue; font-size: large;">codigo php descargar videos de youtube</span><br />
<br />
<br />
<br />
<pre class="brush:cpp">&lt;html&gt;
&lt;head&gt;&lt;title&gt;&lt;/title&gt;
&lt;link rel="stylesheet" type="text/css" href="estilo.css"&gt;
&lt;/head&gt;
&lt;body bgcolor="#E6E6E6"&gt;
&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt;&lt;br&gt; 
&lt;center&gt; 
&lt;form action="index.php" method="post"&gt; 
&lt;input class="textbox" type="text" name="url" placeholder="Ingresa La Url de Youtube o Facebook"&gt;&lt;br&gt;&lt;br&gt;
&lt;input class="botones" type="submit" value="Descargar"&gt;
&lt;/form&gt;
&lt;/center&gt;
&lt;?php
if(isset($_POST['url']) &amp;&amp; !empty($_POST['url']))
{
 $ddr=str_replace("watch?v", "get_video_info?video_id", $_POST['url']);
 
 $data=file_get_contents($ddr);
 parse_str($data);
    $arr=explode(",",$url_encoded_fmt_stream_map);
    parse_str($arr[0]);

    header("Content-disposition: attachment; filename=video.mp4");
    header("Content-type: application/mp4");
    readfile($url); 
}
?&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;
</pre>
<br />
<br />
<br />
<br />
<br />
<br />
<br />
<br />
<br />