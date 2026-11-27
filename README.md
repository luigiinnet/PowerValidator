# Power validation

App web local para verificar, bajo demanda, la conectividad de dos servidores IPv4 por sitio. Cada verificación consulta ambos servidores en orden, registra el resultado individual y presenta un resumen. Si hay respuesta, al menos un equipo es alcanzable. Si ambos quedan sin respuesta, el estado eléctrico se considera indeterminado.

## Ejecutar en Windows

Necesitas Python 3.10 o posterior y acceso de red a los servidores, por ejemplo mediante la VPN correspondiente. La app solo usa la biblioteca estándar de Python.

1. Descomprime el ZIP en una carpeta donde puedas guardar archivos.
2. Abre PowerShell en la carpeta que contiene `app.py` y ejecuta:

   ```powershell
   py -3 app.py
   ```

   Si tu instalación usa el comando `python`, ejecuta `python app.py`.

3. Abre [http://127.0.0.1:5000](http://127.0.0.1:5000) en el navegador.
4. Agrega un sitio con los nombres y las IPv4 de ambos servidores. Pulsa **Verificar sitio** para probarlos. Usa **Editar IPs** para corregir direcciones y el selector superior derecho para alternar entre español e inglés.
5. Para detener la app, pulsa Ctrl+C en PowerShell. Ejecuta una instancia a la vez.

Para probar un resultado mixto, usa primero `127.0.0.1` y luego una IP de tu red que sepas que no responde a ICMP. Invierte las direcciones con **Editar IPs** para comprobar el caso contrario. Los equipos que bloquean ICMP pueden aparecer sin respuesta aunque estén encendidos.

## Archivos CSV

- `sites.csv` se crea al guardar el primer sitio. Al reiniciar la app, se recuperan los sitios guardados.
- `ping_log.csv` se crea al verificar el primer sitio. Almacena la hora local de Windows al inicio de cada intento (incluido el desfase UTC), un identificador común para los dos intentos, el sitio, servidor, IP, estado y duración total en milisegundos. Los estados son `reply`, `no_reply` y `execution_error`.
- Los archivos `*.example.csv` contienen ejemplos ficticios. El repositorio puede incluir estos ejemplos. `.gitignore` excluye los CSV reales. Mantén cerrados los CSV en Excel mientras la app los actualiza.

El contenido de esta carpeta está listo para agregarse a un repositorio de GitHub.
