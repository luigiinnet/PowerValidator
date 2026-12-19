const messages = {
  es: {
    template: "Descargar plantilla",
    exportSites: "Descargar sitios actuales",
    importSites: "Importar Excel",
    excelHelp: "Usa una fila por servidor. Repite el sitio para agregar más servidores. Se omiten duplicados y se conservan los datos existentes.",
    imported: "Servidores agregados",
    excelError: "Revisa la plantilla, los datos y posibles conflictos de nombre o IP. Máximo 2 MB y 10 000 filas.",
    row: "Fila",
    title: "Conectividad de sitios", intro: "Comprueba por ICMP los servidores IPv4 de cada sitio.",
    add: "Agregar sitio", sites: "Sitios", history: "Historial", views: "Vistas", language: "Idioma",
    disclaimer: "La app indica que hay energía en el sitio cuando al menos un servidor responde por ICMP.",
    siteName: "Nombre del sitio", serverName: "Nombre del servidor", ip: "Dirección IPv4",
    addServer: "Agregar servidor", removeServer: "Quitar servidor", cancel: "Cancelar", save: "Guardar",
    edit: "Editar configuración", check: "Verificar sitio", checking: "Verificando…", loading: "Cargando…",
    automatic: "Automático", stopMonitor: "Detener", monitorActive: "Monitoreo activo · cada 60 segundos",
    monitorWaiting: "Esperando la comprobación automática…",
    monitorError: "No se pudo completar la última comprobación automática.",
    lastAttempt: "Último intento", lastReply: "Última respuesta", noData: "Sin registro",
    pending: "Confirmando falta de respuesta",
    emptySites: "Aún no hay sitios", emptySitesBody: "Agrega un sitio para verificar sus servidores.",
    emptyHistory: "Aún no hay verificaciones", emptyHistoryBody: "Los intentos aparecerán aquí después de verificar un sitio.",
    reply: "Responde", no_reply: "Sin respuesta", execution_error: "Error de ejecución",
    powerOn: "Hay energía en el sitio", replies: "Servidores que respondieron",
    neither: "Ningún servidor respondió. Estado eléctrico indeterminado.",
    incomplete: "No se pudo confirmar la conectividad. Estado eléctrico indeterminado.",
    invalid: "Revisa los campos e introduce direcciones IPv4 válidas.",
    failed: "No se pudo completar la operación. Inténtalo de nuevo.",
    timestamp: "Hora local", check_id: "ID de verificación", site: "Sitio", server: "Servidor",
    status: "Estado", duration_ms: "Duración (ms)",
  },
  en: {
    template: "Download template",
    exportSites: "Download current sites",
    importSites: "Import Excel",
    excelHelp: "Use one row per server. Repeat the site to add more servers. Duplicates are skipped and existing data is preserved.",
    imported: "Servers added",
    excelError: "Check the template, data and possible name or IP conflicts. Maximum 2 MB and 10,000 rows.",
    row: "Row",
    title: "Site connectivity", intro: "Check the IPv4 servers at each site using ICMP.",
    add: "Add site", sites: "Sites", history: "History", views: "Views", language: "Language",
    disclaimer: "The app reports power at the site when at least one server replies to an ICMP check.",
    siteName: "Site name", serverName: "Server name", ip: "IPv4 address",
    addServer: "Add server", removeServer: "Remove server", cancel: "Cancel", save: "Save",
    edit: "Edit settings", check: "Check site", checking: "Checking…", loading: "Loading…",
    automatic: "Automatic", stopMonitor: "Stop", monitorActive: "Monitoring active · every 60 seconds",
    monitorWaiting: "Waiting for the automatic check…",
    monitorError: "The last automatic check could not be completed.",
    lastAttempt: "Last attempt", lastReply: "Last reply", noData: "No record",
    pending: "Confirming missed replies",
    emptySites: "No sites yet", emptySitesBody: "Add a site to check its servers.",
    emptyHistory: "No checks yet", emptyHistoryBody: "Attempts will appear here after you check a site.",
    reply: "Reply", no_reply: "No reply", execution_error: "Execution error",
    powerOn: "Site has power", replies: "Servers that replied",
    neither: "No servers replied. Power status is undetermined.",
    incomplete: "Connectivity could not be confirmed. Power status is undetermined.",
    invalid: "Review the fields and enter valid IPv4 addresses.",
    failed: "The operation could not be completed. Try again.",
    timestamp: "Local time", check_id: "Check ID", site: "Site", server: "Server",
    status: "Status", duration_ms: "Duration (ms)",
  },
  "pt-BR": {
    template: "Baixar modelo",
    exportSites: "Baixar sites atuais",
    importSites: "Importar Excel",
    excelHelp: "Use uma linha por servidor. Repita o site para adicionar mais servidores. Duplicatas são ignoradas e os dados existentes são mantidos.",
    imported: "Servidores adicionados",
    excelError: "Confira o modelo, os dados e possíveis conflitos de nome ou IP. Máximo 2 MB e 10.000 linhas.",
    row: "Linha",
    title: "Conectividade dos sites", intro: "Verifique por ICMP os servidores IPv4 de cada site.",
    add: "Adicionar site", sites: "Sites", history: "Histórico", views: "Visualizações", language: "Idioma",
    disclaimer: "O aplicativo indica que há energia no site quando pelo menos um servidor responde por ICMP.",
    siteName: "Nome do site", serverName: "Nome do servidor", ip: "Endereço IPv4",
    addServer: "Adicionar servidor", removeServer: "Remover servidor", cancel: "Cancelar", save: "Salvar",
    edit: "Editar configurações", check: "Verificar site", checking: "Verificando…", loading: "Carregando…",
    automatic: "Automático", stopMonitor: "Parar", monitorActive: "Monitoramento ativo · a cada 60 segundos",
    monitorWaiting: "Aguardando a verificação automática…",
    monitorError: "Não foi possível concluir a última verificação automática.",
    lastAttempt: "Última tentativa", lastReply: "Última resposta", noData: "Sem registro",
    pending: "Confirmando a falta de resposta",
    emptySites: "Ainda não há sites", emptySitesBody: "Adicione um site para verificar seus servidores.",
    emptyHistory: "Ainda não há verificações", emptyHistoryBody: "As tentativas aparecerão aqui após a verificação de um site.",
    reply: "Responde", no_reply: "Sem resposta", execution_error: "Erro de execução",
    powerOn: "Há energia no site", replies: "Servidores que responderam",
    neither: "Nenhum servidor respondeu. Estado da alimentação elétrica indeterminado.",
    incomplete: "Não foi possível confirmar a conectividade. Estado da alimentação elétrica indeterminado.",
    invalid: "Revise os campos e informe endereços IPv4 válidos.",
    failed: "Não foi possível concluir a operação. Tente novamente.",
    timestamp: "Horário local", check_id: "ID da verificação", site: "Site", server: "Servidor",
    status: "Estado", duration_ms: "Duração (ms)",
  },
};

const byId = id => document.getElementById(id);
const form = byId("site-form");
const dialog = byId("editor");
const savedLanguage = localStorage.getItem("power-validation-language");
let language = Object.hasOwn(messages, savedLanguage) ? savedLanguage : "es";
let sites = null;
let history = null;
let view = "sites";
let editing = null;
let addingServer = false;
let removedServers = [];
const results = new Map();
const checking = new Set();
const changingMonitor = new Set();
let monitors = {};
let monitorRevision = 0;
let pollingMonitors = false;
const t = key => messages[language][key];

function element(tag, content, className) {
  const node = document.createElement(tag);
  if (content !== undefined) node.textContent = content;
  if (className) node.className = className;
  return node;
}

function feedback(id, key) {
  const node = byId(id);
  node.hidden = !key;
  node.dataset.message = key || "";
  node.textContent = key ? t(key) : "";
}

async function api(path, method = "GET", body) {
  const options = { method };
  if (body !== undefined) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify(body);
  }
  const response = await fetch("/api/" + path, options);
  if (!response.ok) {
    throw new Error(response.status === 400 ? "invalid" : "failed");
  }
  return response.json();
}

function action(label, handler, primary = false) {
  const button = element("button", t(label), primary ? "primary" : "");
  button.addEventListener("click", handler);
  return button;
}

function empty(title, description) {
  const node = element("div", undefined, "empty");
  const icon = element("span", "◉", "empty-icon");
  icon.setAttribute("aria-hidden", "true");
  node.append(icon, element("h2", t(title)));
  if (description) node.append(element("p", t(description)));
  return node;
}

function* serverIndexes(site) {
  for (let index = 1; site["ip" + index]; index++) yield index;
}

function siteCard(site) {
  const card = element("article", undefined, "card");
  const heading = element("div", undefined, "card-top");
  heading.append(element("h2", site.name));
  card.append(heading);
  const monitor = monitors[site.id];
  const indexes = [...serverIndexes(site)];
  const automatic = monitor?.attempts.length === indexes.length
    && monitor.attempts.every((attempt, offset) => {
      const index = indexes[offset];
      return attempt.ip === site["ip" + index] && attempt.server === site["server" + index];
    });
  const manual = results.get(site.id);
  const attempts = manual && (!automatic || (!monitor.enabled && manual[0]?.timestamp > monitor.attempts[0]?.timestamp))
    ? manual : automatic ? monitor.attempts : null;
  const busy = checking.has(site.id);
  for (const index of indexes) {
    const row = element("div", undefined, "server");
    const details = element("div");
    details.append(element("strong", site["server" + index]), element("span", site["ip" + index], "ip"));
    row.append(details);
    const attempt = attempts?.[index - 1];
    if (attempt) {
      const {duration_ms} = attempt;
      const status = attempt.display_status || attempt.status;
      row.append(element("span", t(status) + " · " + duration_ms + " ms", "status " + status));
      details.append(element("small", t("lastAttempt") + " · " + formatTime(attempt.timestamp), "monitor-detail"));
    }
    if (automatic) {
      const lastReply = monitor.attempts[index - 1].last_reply;
      details.append(element("small", t("lastReply") + " · " + (lastReply ? formatTime(lastReply) : t("noData")), "monitor-detail"));
    }
    card.append(row);
  }
  if (attempts) {
    const replies = attempts.filter(attempt => attempt.status === "reply").length;
    const failed = attempts.some(attempt => attempt.status === "execution_error");
    const summary = replies > 0 ? `${t("powerOn")} · ${t("replies")} (${replies}/${attempts.length})`
      : t(attempts.some(attempt => attempt.display_status === "pending") ? "pending"
        : failed ? "incomplete" : "neither");
    const result = element("p", summary, "result");
    result.setAttribute("role", "status");
    card.append(result);
  }
  const actions = element("div", undefined, "actions");
  const edit = action("edit", () => openEditor(site));
  const addServer = action("addServer", () => openEditor(site, true));
  const check = action(busy ? "checking" : "check", () => verify(site), true);
  const auto = action(monitor?.enabled ? "stopMonitor" : "automatic", () => toggleMonitor(site.id));
  auto.classList.toggle("monitor-active", Boolean(monitor?.enabled));
  auto.disabled = changingMonitor.has(site.id);
  edit.disabled = addServer.disabled = check.disabled = busy;
  if (monitor?.enabled) {
    const label = monitor.error ? "monitorError" : automatic ? "monitorActive" : "monitorWaiting";
    card.append(element("p", t(label), "monitor-detail"));
  }
  actions.append(edit, addServer, auto, check);
  card.append(actions);
  return card;
}

function formatTime(timestamp) {
  return new Date(timestamp).toLocaleString(language);
}

async function toggleMonitor(id) {
  monitorRevision++;
  changingMonitor.add(id);
  feedback("notice");
  render();
  try {
    monitors[id] = await api("sites/" + id + "/monitor", "POST", {
      enabled: !monitors[id]?.enabled,
    });
  } catch {
    feedback("notice", "failed");
  } finally {
    changingMonitor.delete(id);
    render();
  }
}

async function pollMonitors() {
  if (pollingMonitors || changingMonitor.size) return;
  pollingMonitors = true;
  const revision = monitorRevision;
  try {
    const next = await api("monitors");
    if (revision === monitorRevision && JSON.stringify(next) !== JSON.stringify(monitors)) {
      monitors = next;
      if (view === "history") await loadHistory();
      else render();
    }
  } catch {
    feedback("notice", "failed");
  } finally {
    pollingMonitors = false;
  }
}

function renderHistory() {
  const target = byId("history");
  target.replaceChildren();
  if (!history?.length) {
    target.append(history ? empty("emptyHistory", "emptyHistoryBody") : empty("loading"));
    return;
  }
  const wrap = element("div", undefined, "table-wrap");
  const table = element("table");
  const columns = ["timestamp", "site", "server", "ip", "status", "duration_ms", "check_id"];
  const headers = table.createTHead().insertRow();
  for (const key of columns) {
    const heading = element("th", t(key));
    heading.scope = "col";
    headers.append(heading);
  }
  const body = table.createTBody();
  for (const attempt of history) {
    const row = body.insertRow();
    for (const key of columns) {
      const cell = row.insertCell();
      cell.textContent = key === "status" ? t(attempt.status) : attempt[key];
    }
  }
  wrap.append(table);
  target.append(wrap);
}

function render() {
  byId("excel").hidden = view !== "sites";
  document.documentElement.lang = language;
  byId("language").setAttribute("aria-label", t("language"));
  byId("views").setAttribute("aria-label", t("views"));
  for (const node of document.querySelectorAll("[data-t]")) node.textContent = t(node.dataset.t);
  for (const id of ["notice", "form-error"]) feedback(id, byId(id).dataset.message);
  byId("form-title").textContent = t(addingServer ? "addServer" : editing ? "edit" : "add");
  for (const name of ["sites", "history"]) {
    byId(name).hidden = view !== name;
    byId(name).setAttribute("aria-label", t(name));
    byId("show-" + name).setAttribute("aria-pressed", String(view === name));
  }
  if (view === "sites") {
    byId("sites").replaceChildren(...(sites?.length ? sites.map(siteCard)
      : [sites ? empty("emptySites", "emptySitesBody") : empty("loading")]));
  } else {
    renderHistory();
  }
}

function openEditor(site = null, appendServer = false) {
  editing = site;
  addingServer = appendServer;
  removedServers = [];
  form.reset();
  byId("form-title").textContent = t(addingServer ? "addServer" : editing ? "edit" : "add");
  byId("name-field").hidden = addingServer;
  form.elements.name.disabled = addingServer;
  form.elements.name.value = site?.name || "";

  const fields = byId("server-fields");
  fields.replaceChildren();
  const indexes = site ? [...serverIndexes(site)] : [1, 2];
  for (const index of addingServer ? [indexes.length + 1] : indexes) {
    const row = byId("server-fields-template").content.cloneNode(true);
    const legend = row.querySelector("legend");
    legend.textContent = `${t("server")} ${index}`;
    const [server, ip] = row.querySelectorAll("input");
    for (const [input, field] of [[server, "server"], [ip, "ip"]]) {
      input.name = addingServer ? field : field + index;
      input.value = addingServer ? "" : site?.[input.name] || "";
    }
    for (const label of row.querySelectorAll("[data-t]")) label.textContent = t(label.dataset.t);
    if (site && !appendServer) {
      const fieldset = row.querySelector("fieldset");
      const remove = action("removeServer", () => {
        removedServers.push({index, server: site["server" + index], ip: site["ip" + index]});
        fieldset.remove();
        const buttons = fields.querySelectorAll("button");
        if (buttons.length === 1) buttons[0].disabled = true;
        fields.querySelector("input")?.focus();
      });
      remove.type = "button";
      remove.disabled = indexes.length === 1;
      fieldset.append(remove);
    }
    fields.append(row);
  }
  feedback("form-error");
  dialog.showModal();
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  if (removedServers.length) data.remove_servers = removedServers;
  const current = editing;
  byId("save").disabled = byId("cancel").disabled = true;
  const removeButtons = [...byId("server-fields").querySelectorAll("button:not(:disabled)")];
  for (const button of removeButtons) button.disabled = true;
  feedback("form-error");
  try {
    const path = current ? "sites/" + current.id : "sites";
    const saved = addingServer ? await api(path + "/servers", "POST", data)
      : await api(path, current ? "PATCH" : "POST", data);
    if (current) {
      sites = sites.map(site => site.id === saved.id ? saved : site);
      results.delete(saved.id);
    } else {
      sites = [...(sites || []), saved];
    }
    dialog.close();
    view = "sites";
    render();
  } catch (error) {
    feedback("form-error", error.message === "invalid" ? "invalid" : "failed");
  } finally {
    byId("save").disabled = byId("cancel").disabled = false;
    for (const button of removeButtons) button.disabled = false;
  }
});

async function verify(site) {
  checking.add(site.id);
  results.delete(site.id);
  feedback("notice");
  render();
  try {
    results.set(site.id, await api("sites/" + site.id + "/check", "POST", {}));
    if (view === "history") await loadHistory();
  } catch {
    feedback("notice", "failed");
  } finally {
    checking.delete(site.id);
    render();
  }
}

let historyRequest = 0;
async function loadHistory() {
  const request = ++historyRequest;
  try {
    const rows = await api("history");
    if (request === historyRequest) history = rows;
  } catch {
    if (request === historyRequest) feedback("notice", "failed");
  }
  render();
}

byId("add").disabled = true;
byId("add").addEventListener("click", () => openEditor());
byId("cancel").addEventListener("click", () => dialog.close());
dialog.addEventListener("cancel", event => {
  if (byId("save").disabled) event.preventDefault();
});
byId("show-sites").addEventListener("click", () => {
  view = "sites";
  feedback("notice");
  render();
});
byId("show-history").addEventListener("click", () => {
  view = "history";
  feedback("notice");
  render();
  loadHistory();
});
byId("language").value = language;
byId("language").addEventListener("change", event => {
  language = event.target.value;
  localStorage.setItem("power-validation-language", language);
  render();
});
render();
pollMonitors();
setInterval(pollMonitors, 5000);
api("sites").then(rows => {
  sites = rows;
  byId("add").disabled = false;
  render();
}).catch(() => feedback("notice", "failed"));

const workbook = byId("workbook");
byId("import").onclick = () => workbook.click();
workbook.onchange = async () => {
  const file = workbook.files[0];
  if (!file) return;
  workbook.value = "";
  const status = byId("excel-result");
  if (file.size > 2097152 || !file.name.toLowerCase().endsWith(".xlsx")) {
    status.textContent = t("excelError");
    return;
  }
  byId("import").disabled = true;
  status.textContent = t("loading");
  try {
    const response = await fetch("/api/import", {
      method: "POST", body: file,
      headers: {"Content-Type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
    });
    const result = await response.json();
    if (!response.ok) {
      const prefix = result.row ? t("row") + " " + result.row + ". " : "";
      status.textContent = prefix + t(response.status === 400 ? "excelError" : "failed");
      return;
    }
    status.textContent = t("imported") + " · " + result.added;
    sites = await api("sites");
    render();
  } catch {
    status.textContent = t("failed");
  } finally {
    byId("import").disabled = false;
  }
};
