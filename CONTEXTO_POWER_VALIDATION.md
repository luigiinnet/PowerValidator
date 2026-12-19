# PowerValidator — contexto para Codex

## Objetivo y estado

PowerValidator es una aplicación web local para Windows que comprueba la conectividad de dos servidores IPv4 por sitio. Luis confirmó que la app funciona en Windows y que subió el código a un repositorio propio en GitHub. La URL y el estado actual del repositorio se pueden verificar desde el clon local con `git remote -v` y `git status --short --branch`. GitHub aloja el código. Los pings salen de la PC que ejecuta la app, con acceso a la red de los servidores.

## Ejecución y estructura

Desde PowerShell, en la carpeta que contiene `PowerValidator.py`, ejecutar:

```powershell
py -3 PowerValidator.py
```

Abrir [http://127.0.0.1:5000](http://127.0.0.1:5000). Requiere Python 3.10 o posterior y usa la biblioteca estándar. Se detiene con Ctrl+C.

| Ruta | Función |
|---|---|
| `PowerValidator.py` | Servidor HTTP en loopback, API, validación IPv4, persistencia y ejecución de `ping.exe`. |
| `static/index.html`, `static/style.css`, `static/app.js` | Interfaz web, formularios, resultados y traducciones. |
| `sites.csv` | Datos locales de sitios, con dos nombres y dos IPv4 por fila. |
| `ping_log.csv` | Historial local con una fila por intento. |
| `*.example.csv` | Ejemplos ficticios que pueden versionarse. |
| `README.md`, `.gitignore` | Instrucciones de ejecución y exclusión de los CSV con datos reales. |

## Comportamiento acordado

- **Agregar sitio** guarda el nombre del sitio y los nombres e IPv4 de ambos servidores. Los sitios reaparecen al reiniciar.
- **Editar IPs** permite corregir una o ambas direcciones. La app valida las IPv4 y conserva los datos guardados si una dirección es inválida. Después de un guardado válido, limpia el resultado anterior y la siguiente verificación usa las nuevas IP.
- **Verificar sitio** ejecuta ambos pings en orden, incluso si el primero responde. Si ambos responden, lo indica. Si solo uno responde, muestra que el sitio es alcanzable y el estado individual de cada servidor. Si ninguno responde, el estado eléctrico queda indeterminado. Un error de ejecución se distingue de un ping sin respuesta. La conectividad por ICMP aporta evidencia de que un equipo responde, mientras que el estado eléctrico general del sitio queda sin verificar.
- **Historial** registra la hora local de Windows al iniciar cada intento, incluido el desfase UTC, e incluye identificador de verificación, sitio, servidor, IP consultada, estado y duración en milisegundos. Los dos intentos comparten identificador. Editar una IP conserva el historial tal como se registró.
- **Idiomas**. El selector Español / English está arriba a la derecha. La interfaz comienza en español y recuerda la elección en el navegador. El CSV usa los valores estables `reply`, `no_reply` y `execution_error`.

## Retomar con Codex

1. Abrir la carpeta del clon de **PowerValidator** y revisar `README.md`, `PowerValidator.py`, `static/` y las instrucciones del repositorio si existen. Confirmar la raíz y el destino de Git antes de operar.
2. Ante una funcionalidad nueva, acordar alcance, diseño y criterios de aceptación. Esperar aprobación explícita antes de modificar código.
3. Mantener `sites.csv` y `ping_log.csv` fuera de Git. Antes de publicar cambios autorizados, revisar los archivos preparados y confirmar que el remoto apunta al repositorio de PowerValidator, para proteger los demás proyectos.
4. Al verificar cambios, cubrir guardado y recarga de sitios, edición válida e inválida, las cuatro combinaciones de respuesta y los errores de ejecución. Revisar también el registro por intento y que el selector conserve el idioma después de recargar.

La primera entrega verificó edición, persistencia e historial con pings simulados. Luis confirmó después el funcionamiento local en Windows. El detalle de las pruebas manuales en su red queda por documentar.
