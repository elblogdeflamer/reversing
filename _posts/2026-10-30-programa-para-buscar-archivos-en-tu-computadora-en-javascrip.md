---
layout: post
title: "Programa Para Buscar Archivos En Tu Computadora En JavaScript y Node.js"
date: 2026-10-30
---

<p>Hola amigos hoy le pedí a chatgpt que me hiciera un programa para buscar un crackme que está en mi pc, ya que me baje el respaldo de "crackmes.de" y el crackme a buscar es el de matalaz, se puede encontrar rápido sin usar el programa solo por el nombre de usuario, ya que están indexados así, pero yo elegí ese para la prueba, para probar el programa.</p><p>Bueno empecemos les mostraré el programa primero ya ustedes lo copean y lo pegan en el bloc de notas y lo aguardan como "buscar.js"</p><p>
  
  
  </p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">// Cargar módulos
const fs = require("fs");
const path = require("path");
const readline = require("readline");

// Configurar entrada y salida de texto
let opciones = {
    input: process.stdin,
    output: process.stdout
};

// Crear interfaz de consola
let rl = readline.createInterface(opciones);

// Variable para guardar la ruta
let carpeta = "";

// Función para buscar archivos en carpetas y subcarpetas
function buscar(dir, nombre)
{
    let archivos;

    // Obtener archivos de la carpeta
    try
    {
        archivos = fs.readdirSync(dir);
    }
    catch (e)
    {
        return;
    }

    // Recorrer todos los elementos encontrados
    for (let i = 0; i &lt; archivos.length; i++)
    {
        // Obtener la ruta completa
        let ruta = path.join(dir, archivos[i]);

        try
        {
            // Comprobar si es una carpeta
            if (fs.statSync(ruta).isDirectory())
            {
                // Entrar en la subcarpeta
                buscar(ruta, nombre);
            }
            // Comprobar si el nombre coincide
            else if (archivos[i].includes(nombre))
            {
                // Mostrar la ruta del archivo
                console.log(ruta);
            }
        }
        catch (e) {}
    }
}

// Función para recibir el nombre del archivo
function preguntarNombre(nombre)
{
    // Iniciar búsqueda
    buscar(carpeta, nombre);

    // Cerrar interfaz
    rl.close();
}

// Solicitar la ruta de búsqueda
rl.question("Ruta: ", function(ruta)
{
    carpeta = ruta.trim();

    // Comprobar si la ruta existe
    if (!fs.existsSync(carpeta))
    {
        console.log("La ruta no existe.");
        rl.close();
        return;
    }

    // Comprobar si es una carpeta
    if (!fs.statSync(carpeta).isDirectory())
    {
        console.log("La ruta no es una carpeta.");
        rl.close();
        return;
    }

    // Solicitar nombre del archivo
    rl.question("Nombre: ", preguntarNombre);
});
</code></pre></div>

  
  
  
  
  
  
  <p></p><p>Como ven el programa ya trae sus comentarios por si no lo entienden, ya que lo tenemos aguardado en el escritorio abrimos el CMD o símbolo del sistema y lo ejecutamos así</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiEClHxaTyfgPzQyllFuqJocaxYMv-0FEXYCRYDRXJP9w217U32GVY3PK21-NdBcdxwx8Y2c1g1zGzl6hCs8LpjR3-PQdvK8W2-rhqCIB9Y7nmugFyE-XwBtKJcKneGSKD8_KN8GwhCkspiCrBw9QWEZZb0CKKJQh5sf_2aMzOlobwJ76mEgj8rIarw2L4/s674/Captura%20de%20pantalla%202026-10-30%20082443.png" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="220" data-original-width="674" height="130" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiEClHxaTyfgPzQyllFuqJocaxYMv-0FEXYCRYDRXJP9w217U32GVY3PK21-NdBcdxwx8Y2c1g1zGzl6hCs8LpjR3-PQdvK8W2-rhqCIB9Y7nmugFyE-XwBtKJcKneGSKD8_KN8GwhCkspiCrBw9QWEZZb0CKKJQh5sf_2aMzOlobwJ76mEgj8rIarw2L4/w400-h130/Captura%20de%20pantalla%202026-10-30%20082443.png" width="400" /></a></div><br /><p>Nos pide la ruta de la carpeta yo le daré esta</p><p>



</p><div style="background-color: white; overflow-x: scroll; overflow-y: hidden; overflow: scroll hidden;">
<pre class="prettyprint"><code class="py">C:\Users\zeta_\Music\COPIA DE crackmes.de\users
</code></pre></div>






<p></p><p>Y luego no pide el nombre del archivo yo le pondré este, como en la imagen</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiwr8ELsruCS9Z4VvVvW2NtTba53gEcu7m1U7smnc7vLPtkkhcEgkWrLEHtShs6Yze2EO0vbREg2ss3xDs0QKL04hhVR19wqdf00jgdRHMoRPp42AhT53jYDCCcfBexzph1OaitKIG7l07Z4erF1G4f2hIZw3qauil8VmlctUya3HxM7Id7xcDW97xPblw/s625/Captura%20de%20pantalla%202026-10-30%20082805.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="238" data-original-width="625" height="153" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiwr8ELsruCS9Z4VvVvW2NtTba53gEcu7m1U7smnc7vLPtkkhcEgkWrLEHtShs6Yze2EO0vbREg2ss3xDs0QKL04hhVR19wqdf00jgdRHMoRPp42AhT53jYDCCcfBexzph1OaitKIG7l07Z4erF1G4f2hIZw3qauil8VmlctUya3HxM7Id7xcDW97xPblw/w400-h153/Captura%20de%20pantalla%202026-10-30%20082805.png" width="400" /></a></div><br /><p>Y para finalizar damos enter y nos arroja una serie de resultados, ya que la palabra crackme.zip se repite mucho, pero para saber si encontró el archivo que buscábamos o si lo mostró en la serie de resultados daremos clic derecho en la pestaña del CMD así</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9Mnu61wW6KMf9rtj76MjGE8brBfqzUQNgL_KqkmcyLiEynpWWX0biejExba6m8hxLBcOihXV95O0CBkykAXumvIF-hmk9xaG6WPPkNc6FxDHsqyMivM6UadMZ9KiILfBXZCxd8moGUHs988HH57A3PhdyBkkj61nYbVXjgNE-3SB80xdT2R4VA0XHt2Y/s535/Captura%20de%20pantalla%202026-10-30%20083209.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="431" data-original-width="535" height="258" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9Mnu61wW6KMf9rtj76MjGE8brBfqzUQNgL_KqkmcyLiEynpWWX0biejExba6m8hxLBcOihXV95O0CBkykAXumvIF-hmk9xaG6WPPkNc6FxDHsqyMivM6UadMZ9KiILfBXZCxd8moGUHs988HH57A3PhdyBkkj61nYbVXjgNE-3SB80xdT2R4VA0XHt2Y/s320/Captura%20de%20pantalla%202026-10-30%20083209.png" width="320" /></a></div><br /><p>Y damos clic en buscar y escribimos el nombre de usuario y nos arroja esto</p><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKK92QDDaUTcZjU1HEY97n6m3WrqQeQ5uuYE9n0bIUethAlE7XaeZ_OyQ8m0U_-LJ6ib4Oid21VBDyUXmSL7_KfJjXrlI5kDK9WjSkf0jd9I3BgY9Yu3BxgUWwrzfW1_SDvhNlYvEe5D3SWi2YH3e1w1ZpMIUD-Bg7bQrptVDt78jkmDcSW5RCVPgzb3c/s1099/Captura%20de%20pantalla%202026-10-30%20083420.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="322" data-original-width="1099" height="118" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKK92QDDaUTcZjU1HEY97n6m3WrqQeQ5uuYE9n0bIUethAlE7XaeZ_OyQ8m0U_-LJ6ib4Oid21VBDyUXmSL7_KfJjXrlI5kDK9WjSkf0jd9I3BgY9Yu3BxgUWwrzfW1_SDvhNlYvEe5D3SWi2YH3e1w1ZpMIUD-Bg7bQrptVDt78jkmDcSW5RCVPgzb3c/w400-h118/Captura%20de%20pantalla%202026-10-30%20083420.png" width="400" /></a></div><br /><p>Como vemos si lo encontró, esto quiere decir que el programa si funciona, ojalá a alguien le sirva este programa... yo puse como ejemplo la copia de crackmes.de y me mostró varios resultados porque se repite mucho ese nombre de archivo, pero si ustedes buscan uno que casi no se repita mostrara menos resultados, otra cosa el programa distingue entre mayúsculas y minúsculas</p><p>Bueno saludos Flamer</p>