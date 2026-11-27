const translations = {
  es: {
    sites: "Sitios", add: "Agregar sitio", empty: "Agrega un sitio con dos servidores para comenzar.",
    siteName: "Nombre del sitio", serverName: "Nombre del servidor", address: "Dirección IPv4",
    cancel: "Cancelar", save: "Guardar", edit: "Editar IPs", check: "Verificar sitio",
    checking: "Verificando…", server: "Servidor", both: "Ambos servidores responden.",
    mixed: "Sitio alcanzable. Hay respuesta de un servidor.", neither: "Ningún servidor responde. Estado eléctrico indeterminado.",
    uncertain: "Verificación incompleta. Estado eléctrico indeterminado.",
    partial: "Sitio alcanzable. La verificación del otro servidor tuvo un error.",
    reply: "Responde", no_reply: "Sin respuesta", execution_error: "Error al ejecutar el ping",
    logFailure: "No se pudo guardar todo el historial. Revisa si el CSV está abierto o bloqueado.",
    invalid_name: "Escribe un nombre válido de hasta 80 caracteres. Evita iniciar con =, +, - o @.",
    invalid_ip: "Escribe una dirección IPv4 válida.", duplicate_ip: "Usa una IP distinta para cada servidor.",
    storage_error: "No se pudo leer o guardar el CSV de sitios. Revisa el archivo y ciérralo si lo tienes abierto.",
    request_error: "No se pudo completar la operación.", load_error: "No se pudieron cargar los sitios."
  },
  en: {
    sites: "Sites", add: "Add site", empty: "Add a site with two servers to get started.",
    siteName: "Site name", serverName: "Server name", address: "IPv4 address",
    cancel: "Cancel", save: "Save", edit: "Edit IPs", check: "Check site",
    checking: "Checking…", server: "Server", both: "Both servers reply.",
    mixed: "Site reachable. One server replies.", neither: "Neither server replies. Power status is undetermined.",
    uncertain: "Check incomplete. Power status is undetermined.",
    partial: "Site reachable. The other server check encountered an error.",
    reply: "Replies", no_reply: "No reply", execution_error: "Ping execution error",
    logFailure: "Some history could not be saved. Check whether the CSV is open or locked.",
    invalid_name: "Enter a valid name up to 80 characters. Avoid starting with =, +, - or @.",
    invalid_ip: "Enter a valid IPv4 address.", duplicate_ip: "Use a different IP for each server.",
    storage_error: "Could not read or save the sites CSV. Check the file and close it if open.",
    request_error: "The operation could not be completed.", load_error: "Could not load sites."
  }
};

const select = document.querySelector("#language");
const container = document.querySelector("#sites");
const editor = document.querySelector("#editor");
const form = document.querySelector("#site-form");
const pageError = document.querySelector("#page-error");
const formError = document.querySelector("#form-error");
const save = document.querySelector("#save");
const siteResults = new Map();
const pending = new Set();
let sites = [];
let editing = null;
let loaded = false;
let loadingError = null;
select.value = localStorage.getItem("pv-language") === "en" ? "en" : "es";
const t = key => translations[select.value][key] || translations[select.value].request_error;

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}

async function api(url, method = "GET", body = {}) {
  const response = await fetch(url, method === "GET" ? {} : {
    method, headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
  });
  const data = await response.json();
  if (!response.ok) throw data;
  return data;
}

function summary(results) {
  const statuses = results.map(row => row.status);
  const replies = statuses.filter(status => status === "reply").length;
  if (replies === 2) return "both";
  if (statuses.includes("execution_error")) return replies ? "partial" : "uncertain";
  return replies ? "mixed" : "neither";
}

function render() {
  document.documentElement.lang = select.value;
  document.querySelectorAll("[data-text]").forEach(node => {
    node.textContent = t(node.dataset.text);
  });
  pageError.hidden = !loadingError;
  pageError.textContent = loadingError ? t(loadingError) : "";
  document.querySelector("#add").disabled = !loaded;
  document.querySelector("#empty").hidden = !loaded || sites.length > 0;
  container.replaceChildren();
  for (const site of sites) {
    const card = element("article");
    const servers = element("ul");
    servers.append(element("li", site.name1 + " · " + site.ip1), element("li", site.name2 + " · " + site.ip2));
    const actions = element("div", "", "actions");
    const busy = pending.has(site.id);
    const checkButton = element("button", t(busy ? "checking" : "check"));
    const editButton = element("button", t("edit"), "secondary");
    checkButton.disabled = editButton.disabled = busy;
    checkButton.onclick = () => checkSite(site.id);
    editButton.onclick = () => openEditor(site);
    actions.append(checkButton, editButton);
    card.append(element("h3", site.site), servers, actions);
    const result = element("div", "", "result");
    result.setAttribute("role", "status");
    const latest = siteResults.get(site.id);
    if (latest?.error) result.append(element("p", t(latest.error)));
    if (latest?.results) {
      result.append(element("strong", t(summary(latest.results))));
      for (const row of latest.results) {
        result.append(element("p", row.server + " · " + t(row.status) + " · " + row.duration_ms + " ms"));
      }
      if (!latest.logged) result.append(element("p", t("logFailure")));
    }
    card.append(result);
    container.append(card);
  }
}

async function checkSite(id) {
  if (pending.has(id)) return;
  pending.add(id);
  siteResults.delete(id);
  render();
  try {
    siteResults.set(id, await api("/api/sites/" + encodeURIComponent(id) + "/check", "POST"));
  } catch (error) {
    siteResults.set(id, {error: error.error || "request_error"});
  } finally {
    pending.delete(id);
    render();
  }
}

function openEditor(site = null) {
  editing = site;
  form.reset();
  formError.hidden = true;
  document.querySelector("#form-title").textContent = t(site ? "edit" : "add");
  for (const field of ["site", "name1", "name2"]) {
    document.querySelector("#" + field + "-label").hidden = Boolean(site);
    form.elements[field].disabled = Boolean(site);
  }
  for (const number of [1, 2]) {
    document.querySelector("#server" + number).textContent = site ? site["name" + number] : t("server") + " " + number;
    form.elements["ip" + number].value = site ? site["ip" + number] : "";
  }
  editor.showModal();
}

form.onsubmit = async event => {
  event.preventDefault();
  const site = editing;
  const fields = Object.fromEntries(new FormData(form));
  save.disabled = true;
  document.querySelector("#cancel").disabled = true;
  formError.hidden = true;
  try {
    const updated = await api(site ? "/api/sites/" + encodeURIComponent(site.id) : "/api/sites", site ? "PUT" : "POST", fields);
    if (site) {
      sites = sites.map(item => item.id === updated.id ? updated : item);
      siteResults.delete(updated.id);
    } else {
      sites.push(updated);
    }
    editor.close();
    render();
  } catch (error) {
    formError.textContent = t(error.error || "request_error");
    formError.hidden = false;
    if (error.field) form.elements[error.field].focus();
  } finally {
    save.disabled = false;
    document.querySelector("#cancel").disabled = false;
  }
};

editor.addEventListener("cancel", event => { if (save.disabled) event.preventDefault(); });
document.querySelector("#cancel").onclick = () => editor.close();
document.querySelector("#add").onclick = () => openEditor();
select.onchange = () => {
  localStorage.setItem("pv-language", select.value);
  render();
};
render();
api("/api/sites").then(data => {
  sites = data;
  loaded = true;
}).catch(error => {
  loadingError = error.error || "load_error";
}).finally(render);
