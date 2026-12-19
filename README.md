# PowerValidator

Aplicación web local para comprobar por ICMP los servidores IPv4 por sitio. Requiere Windows y Python 3.10 o posterior. Para trabajar con Excel necesita openpyxl y defusedxml.

Abre PowerShell en la carpeta que contiene `PowerValidator.py` y ejecuta:

```powershell
py -3 -m pip install -r requirements.txt
py -3 PowerValidator.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). Para detener el servidor, presiona Ctrl+C.

Agrega un sitio con dos servidores iniciales. En la tarjeta del sitio, selecciona **Agregar servidor**, escribe su nombre y dirección IPv4 y pulsa **Guardar**. Puedes editar los servidores desde **Editar configuración**. **Verificar sitio** comprueba todos los servidores en orden. Si al menos uno responde por ICMP, la tarjeta muestra **Hay energía en el sitio** y el número de servidores que respondieron. Si ninguno responde, el estado eléctrico queda indeterminado.

La versión 2 guarda los sitios, servidores e intentos de ping en `power_validation.sqlite3`, junto a `PowerValidator.py`. En el primer arranque importa `sites.csv` y `ping_log.csv` si existen. Los conserva como respaldo. Los archivos `*.example.csv` contienen datos ficticios. El selector recuerda el idioma en el navegador.

Pulsa **Automático** en un sitio para comprobar sus servidores de inmediato y cada 60 segundos. Pulsa **Detener** para detener el monitoreo. Puedes cerrar el navegador y dejar `PowerValidator.py` en ejecución. Después de reiniciar la aplicación, vuelve a activar los sitios que quieras monitorear.

En modo automático, la tarjeta muestra el último intento y la última respuesta de cada servidor. El estado cambia a **Sin respuesta** tras tres comprobaciones consecutivas sin respuesta y vuelve a **Responde** en cuanto se recibe una. El historial registra todos los intentos.


## Precargar sitios desde Excel

En **Sitios → Excel (.xlsx)** descarga la plantilla vacía o los sitios actuales. Conserva los encabezados de la primera hoja y escribe una fila por servidor, sin fórmulas.

| Sitio | Servidor | IPv4 |
| --- | --- | --- |
| Norte | Equipo 1 | 192.0.2.10 |
| Norte | Equipo 2 | 192.0.2.11 |

Guarda el archivo y pulsa **Importar Excel**. La selección inicia la carga. Se pueden importar hasta 10 000 filas de datos y 2 MB. Se agrupa por nombre de sitio sin distinguir mayúsculas. Se agregan sitios y servidores nuevos, incluso sitios con un solo servidor. Los duplicados exactos se omiten. Un nombre de sitio ambiguo, una IPv4 inválida o un conflicto de nombre o IP dentro del sitio cancela toda la carga. Para modificar o eliminar servidores usa **Editar configuración**.

## Consultar la API y practicar SQL

- `GET /api/sites` devuelve los sitios con sus servidores.
- `GET /api/history` devuelve los intentos más recientes primero. Puedes combinar `site_id`, `status` (`reply`, `no_reply` o `execution_error`), `from` (inclusive), `to` (exclusivo) y `limit` (entre 1 y 10 000). Usa fechas ISO 8601. Las fechas sin zona horaria se interpretan en UTC.
- `GET /api/history/summary` devuelve el total de intentos, el número de respuestas y el porcentaje de respuesta por sitio. El porcentaje es `null` si todavía no hay intentos asociados.

Abre [este ejemplo de historial filtrado](http://127.0.0.1:5000/api/history?status=no_reply&limit=10) con la aplicación en ejecución. Los intentos importados se asocian a un sitio cuando su nombre coincide con un único sitio importado. Los demás aparecen en el historial general.

Con Python 3.12 o posterior, puedes ejecutar una consulta SQL desde PowerShell.

```powershell
py -3 -m sqlite3 power_validation.sqlite3 "SELECT sites.name, COUNT(ping_attempts.id) AS attempts FROM sites LEFT JOIN ping_attempts ON sites.id = ping_attempts.site_id GROUP BY sites.id, sites.name;"
```
