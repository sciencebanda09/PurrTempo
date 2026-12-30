const BROAD_ORIGIN = "*://*/*"
const STORAGE_KEY = "sites"
const DOMAIN = /^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/

function normalizeDomain(value) {
  let host = String(value || "").trim().toLowerCase()
  if (!host) return ""
  if (host.includes("://")) {
    try { host = new URL(host).hostname } catch { return "" }
  }
  host = host.replace(/^www\./, "").replace(/\.$/, "")
  return DOMAIN.test(host) ? host : ""
}

async function readSites() {
  const {sites = []} = await chrome.storage.local.get({[STORAGE_KEY]: []})
  return [...new Set((Array.isArray(sites) ? sites : []).map(normalizeDomain).filter(Boolean))]
}

async function hasBroadAccess() {
  const {origins = []} = await chrome.permissions.getAll()
  return origins.includes(BROAD_ORIGIN)
}

function hostAllowed(hostname, sites) {
  const host = String(hostname || "").toLowerCase().replace(/\.$/, "")
  return sites.some(domain => host === domain || host.endsWith("." + domain))
}

function matchesFor(sites) {
  return sites.map(domain => `*://*.${domain}/*`)
}

async function migrateLegacy() {
  const {origins = []} = await chrome.permissions.getAll()
  const legacy = origins.filter(origin => origin.startsWith("*://*.") && origin.endsWith("/*"))
  if (!legacy.length) return
  const found = legacy.map(origin => normalizeDomain(origin.slice(6, -2))).filter(Boolean)
  const {sites = []} = await chrome.storage.local.get({[STORAGE_KEY]: []})
  const merged = [...new Set([...sites.map(normalizeDomain).filter(Boolean), ...found])].sort()
  await chrome.storage.local.set({[STORAGE_KEY]: merged})
  await chrome.permissions.remove({origins: legacy}).catch(() => {})
}

async function performSync() {
  await migrateLegacy()
  const sites = await readSites()
  const broad = await hasBroadAccess()
  const existing = await chrome.scripting.getRegisteredContentScripts()
  if (existing.length) await chrome.scripting.unregisterContentScripts()
  if (!broad || !sites.length) return
  const matches = matchesFor(sites)
  try {
    await chrome.scripting.registerContentScripts([{
      id: "guard", matches, js: ["guard.js"], runAt: "document_start"
    }])
  } catch { return }
  for (const tab of await chrome.tabs.query({url: matches})) {
    if (tab.id == null) continue
    await chrome.scripting.executeScript({target: {tabId: tab.id}, files: ["guard.js"]}).catch(() => {})
  }
}

let queue = Promise.resolve()
function sync() {
  queue = queue.then(performSync, performSync).catch(() => {})
  return queue
}

chrome.permissions.onAdded.addListener(sync)
chrome.permissions.onRemoved.addListener(sync)
chrome.runtime.onInstalled.addListener(sync)
chrome.runtime.onStartup.addListener(sync)
chrome.storage.onChanged.addListener((changes, area) => {
  if (area === "local" && changes[STORAGE_KEY]) sync()
})
sync()

async function state(sender) {
  if (sender && sender.tab) {
    if (!/^https?:/i.test(sender.url || "")) return false
    let hostname
    try { hostname = new URL(sender.url).hostname } catch { return false }
    if (!await hasBroadAccess()) return false
    if (!hostAllowed(hostname, await readSites())) return false
  }
  const response = await fetch("http://127.0.0.1:47321/focus", {
    cache: "no-store", signal: AbortSignal.timeout(1250), redirect: "error"
  })
  return (await response.json()) === true
}

async function notifyBlocked(sender) {
  if (!await state(sender)) return false
  try {
    const response = await fetch("http://127.0.0.1:47321/blocked", {
      cache: "no-store", signal: AbortSignal.timeout(1250), redirect: "error"
    })
    return response.ok
  } catch { return false }
}

async function closeTab(sender) {
  if (!sender.tab || sender.tab.id == null) return false
  if (!await state(sender)) return false
  try {
    await chrome.tabs.remove(sender.tab.id)
    return true
  } catch { return false }
}

chrome.runtime.onMessage.addListener((msg, sender, respond) => {
  if (msg === "state") {
    state(sender).then(respond, () => respond(sender && sender.tab ? false : null))
    return true
  }
  if (msg && typeof msg === "object") {
    if (msg.type === "blocked") {
      notifyBlocked(sender).then(respond, () => respond(false))
      return true
    }
    if (msg.type === "closeTab") {
      closeTab(sender).then(respond, () => respond(false))
      return true
    }
  }
})
