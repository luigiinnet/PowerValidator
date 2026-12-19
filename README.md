# PowerValidator

[Español](#español) · [English](#english) · [Português (Brasil)](#português-brasil)

## Español

### Instalación e inicio

Aplicación web local para comprobar por ICMP los servidores IPv4 por sitio. Requiere Windows y Python 3.10 o posterior. El primer comando instala las dependencias de Excel, `openpyxl` y `defusedxml`.

Abre PowerShell en la carpeta que contiene `PowerValidator.py` y ejecuta:

```powershell
py -3 -m pip install -r requirements.txt
py -3 PowerValidator.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). Para detener el servidor, presiona Ctrl+C.

### Sitios y servidores

Pulsa **Agregar sitio** y registra dos servidores iniciales. En la tarjeta del sitio, selecciona **Agregar servidor**, escribe su nombre y dirección IPv4 y pulsa **Guardar**. Puedes editar los servidores desde **Editar configuración**. **Verificar sitio** comprueba todos los servidores en orden. Si al menos uno responde por ICMP, la tarjeta muestra **Hay energía en el sitio** y el número de servidores que respondieron. Si ninguno responde, el estado eléctrico queda indeterminado.

La versión 2 guarda los sitios, servidores e intentos de ping en `power_validation.sqlite3`, junto a `PowerValidator.py`. En el primer arranque importa `sites.csv` y `ping_log.csv` si existen. Los conserva como respaldo. Los archivos `*.example.csv` contienen datos ficticios. El selector recuerda el idioma en el navegador.

### Monitoreo automático

Pulsa **Automático** en un sitio para comprobar sus servidores de inmediato y cada 60 segundos. Pulsa **Detener** para detener el monitoreo. Puedes cerrar el navegador y dejar `PowerValidator.py` en ejecución. Después de reiniciar la aplicación, vuelve a activar los sitios que quieras monitorear.

En modo automático, la tarjeta muestra el último intento y la última respuesta de cada servidor. El estado cambia a **Sin respuesta** tras tres comprobaciones consecutivas sin respuesta y vuelve a **Responde** en cuanto se recibe una. El historial registra todos los intentos.

### Precargar sitios desde Excel

En **Sitios → Excel (.xlsx)** descarga la plantilla vacía o los sitios actuales. Conserva los encabezados de la primera hoja y escribe una fila por servidor, sin fórmulas.

| Sitio | Servidor | IPv4 |
| --- | --- | --- |
| Norte | Equipo 1 | 192.0.2.10 |
| Norte | Equipo 2 | 192.0.2.11 |

Guarda el archivo y pulsa **Importar Excel**. La selección inicia la carga. Se pueden importar hasta 10 000 filas de datos y 2 MB. Se agrupa por nombre de sitio sin distinguir mayúsculas. Se agregan sitios y servidores nuevos, incluso sitios con un solo servidor. Los duplicados exactos se omiten. Un nombre de sitio ambiguo, una IPv4 inválida o un conflicto de nombre o IP dentro del sitio cancela toda la carga. Para modificar o eliminar servidores usa **Editar configuración**.

### Consultar la API y practicar SQL

- `GET /api/sites` devuelve los sitios con sus servidores.
- `GET /api/history` devuelve los intentos más recientes primero. Puedes combinar `site_id`, `status` (`reply`, `no_reply` o `execution_error`), `from` (inclusive), `to` (exclusivo) y `limit` (entre 1 y 10 000). Usa fechas ISO 8601. Las fechas sin zona horaria se interpretan en UTC.
- `GET /api/history/summary` devuelve el total de intentos, el número de respuestas y el porcentaje de respuesta por sitio. El porcentaje es `null` si todavía no hay intentos asociados.

Abre [este ejemplo de historial filtrado](http://127.0.0.1:5000/api/history?status=no_reply&limit=10) con la aplicación en ejecución. Los intentos importados se asocian a un sitio cuando su nombre coincide con un único sitio importado. Los demás aparecen en el historial general.

Con Python 3.12 o posterior, puedes ejecutar una consulta SQL desde PowerShell.

```powershell
py -3 -m sqlite3 power_validation.sqlite3 "SELECT sites.name, COUNT(ping_attempts.id) AS attempts FROM sites LEFT JOIN ping_attempts ON sites.id = ping_attempts.site_id GROUP BY sites.id, sites.name;"
```

## English

### Installation and startup

PowerValidator is a local web app that checks IPv4 servers at each site using ICMP. It requires Windows and Python 3.10 or later. The first command installs the Excel dependencies, `openpyxl` and `defusedxml`.

Open PowerShell in the folder containing `PowerValidator.py` and run both commands.

```powershell
py -3 -m pip install -r requirements.txt
py -3 PowerValidator.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Press Ctrl+C in PowerShell to stop the server.

### Sites and servers

Select **Add site** and enter the first two servers. To add another server, select **Add server** on the site card, enter its name and IPv4 address, then select **Save**. Use **Edit settings** to change server details.

**Check site** checks each server in sequence. If at least one replies to an ICMP ping, the card displays **Site has power** and the number of servers that replied. If none reply, the power status remains unknown.

Version 2 stores sites, servers and ping attempts in `power_validation.sqlite3` alongside `PowerValidator.py`. On first launch, the app imports `sites.csv` and `ping_log.csv` if present and keeps the original files as backups. The `*.example.csv` files contain fictional data. Your browser remembers your language selection.

### Automatic monitoring

Select **Automatic** to check a site immediately and every 60 seconds. Select **Stop** to end monitoring. You can close the browser while `PowerValidator.py` is running. After restarting the app, enable monitoring again for each site you want to check.

The site card shows the latest attempt and the latest reply for each server. After three consecutive checks without a reply, the status changes to **No reply**. It returns to **Reply** as soon as the server responds. The history records every attempt.

### Import sites from Excel

Under **Sites → Excel (.xlsx)**, download the blank template or the current sites. Keep the Spanish column headers on the first worksheet exactly as shown. Enter one row per server without formulas.

| Sitio | Servidor | IPv4 |
| --- | --- | --- |
| Norte | Equipo 1 | 192.0.2.10 |
| Norte | Equipo 2 | 192.0.2.11 |

Save the workbook and select **Import Excel**. Import starts when you choose the file. The limits are 10,000 data rows and 2 MB. The app groups rows by site name, ignoring case. It adds new sites and servers, including sites with just one server, and skips exact duplicates.

An ambiguous site name, an invalid IPv4 address or a conflicting server name or IP address within a site cancels the entire import. Use **Edit settings** to change or remove servers.

### Query the API and practice SQL

- `GET /api/sites` returns sites and their servers.
- `GET /api/history` returns the latest attempts first. Combine `site_id`, `status` (`reply`, `no_reply` or `execution_error`), `from` (inclusive), `to` (exclusive) and `limit` (1 to 10,000). Use ISO 8601 dates. Dates without a time zone are interpreted as UTC.
- `GET /api/history/summary` returns total attempts, replies and the reply percentage for each site. The percentage is `null` if a site has no associated attempts.

With the app running, open [this filtered history example](http://127.0.0.1:5000/api/history?status=no_reply&limit=10). Imported attempts are linked to a site only when the name matches exactly one imported site. Other attempts remain visible in the overall history.

With Python 3.12 or later, run this SQL query in PowerShell.

```powershell
py -3 -m sqlite3 power_validation.sqlite3 "SELECT sites.name, COUNT(ping_attempts.id) AS attempts FROM sites LEFT JOIN ping_attempts ON sites.id = ping_attempts.site_id GROUP BY sites.id, sites.name;"
```

## Português (Brasil)

### Instalação e inicialização

O PowerValidator é um aplicativo web local que verifica os servidores IPv4 de cada site por ICMP. Requer Windows e Python 3.10 ou superior. O primeiro comando instala as dependências do Excel, `openpyxl` e `defusedxml`.

Abra o PowerShell na pasta que contém `PowerValidator.py` e execute os dois comandos.

```powershell
py -3 -m pip install -r requirements.txt
py -3 PowerValidator.py
```

Acesse [http://127.0.0.1:5000](http://127.0.0.1:5000). Para encerrar o servidor, pressione Ctrl+C no PowerShell.

### Sites e servidores

Selecione **Adicionar site** e cadastre os dois primeiros servidores. Para incluir outro servidor, selecione **Adicionar servidor** no cartão do site, informe o nome e o endereço IPv4 e clique em **Salvar**. Use **Editar configurações** para alterar os dados dos servidores.

**Verificar site** verifica os servidores em sequência. Se pelo menos um responder ao ping ICMP, o cartão exibirá **Há energia no site** e o número de servidores que responderam. Se nenhum responder, a situação do fornecimento de energia ficará indeterminada.

A versão 2 armazena os sites, os servidores e as tentativas de ping em `power_validation.sqlite3`, na mesma pasta de `PowerValidator.py`. Na primeira execução, o aplicativo importa `sites.csv` e `ping_log.csv`, se existirem, e mantém os originais como cópias de segurança. Os arquivos `*.example.csv` contêm dados fictícios. O navegador lembra o idioma selecionado.

### Monitoramento automático

Selecione **Automático** para verificar o site imediatamente e a cada 60 segundos. Clique em **Parar** para encerrar o monitoramento. Você pode fechar o navegador enquanto `PowerValidator.py` estiver em execução. Depois de reiniciar o aplicativo, reative o monitoramento em cada site desejado.

O cartão mostra a última tentativa e a última resposta de cada servidor. Após três verificações consecutivas sem resposta, o estado muda para **Sem resposta**. Assim que o servidor responde, o estado volta para **Responde**. O histórico registra todas as tentativas.

### Importar sites do Excel

Em **Sites → Excel (.xlsx)**, baixe o modelo em branco ou os sites atuais. Mantenha os cabeçalhos em espanhol na primeira planilha exatamente como aparecem abaixo. Preencha uma linha por servidor, sem fórmulas.

| Sitio | Servidor | IPv4 |
| --- | --- | --- |
| Norte | Equipo 1 | 192.0.2.10 |
| Norte | Equipo 2 | 192.0.2.11 |

Salve o arquivo e clique em **Importar Excel**. A importação começa assim que você seleciona o arquivo. Os limites são de 10.000 linhas de dados e 2 MB. O aplicativo agrupa as linhas pelo nome do site, sem diferenciar maiúsculas de minúsculas. Ele adiciona novos sites e servidores, inclusive sites com apenas um servidor, e ignora duplicatas exatas.

Um nome de site ambíguo, um endereço IPv4 inválido ou um conflito de nome ou IP de servidor no mesmo site cancela toda a importação. Use **Editar configurações** para alterar ou remover servidores.

### Consultar a API e praticar SQL

- `GET /api/sites` retorna os sites e seus servidores.
- `GET /api/history` retorna as tentativas mais recentes primeiro. Combine `site_id`, `status` (`reply`, `no_reply` ou `execution_error`), `from` (inclusivo), `to` (exclusivo) e `limit` (de 1 a 10.000). Use datas no formato ISO 8601. Datas sem fuso horário são interpretadas em UTC.
- `GET /api/history/summary` retorna o total de tentativas, o número de respostas e o percentual de respostas por site. O percentual é `null` quando não há tentativas associadas ao site.

Com o aplicativo em execução, abra [este exemplo de histórico filtrado](http://127.0.0.1:5000/api/history?status=no_reply&limit=10). As tentativas importadas são associadas a um site quando o nome corresponde a um único site importado. As demais aparecem no histórico geral.

Com Python 3.12 ou superior, execute esta consulta SQL no PowerShell.

```powershell
py -3 -m sqlite3 power_validation.sqlite3 "SELECT sites.name, COUNT(ping_attempts.id) AS attempts FROM sites LEFT JOIN ping_attempts ON sites.id = ping_attempts.site_id GROUP BY sites.id, sites.name;"
```
