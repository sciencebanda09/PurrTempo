const BROAD_ORIGIN = "*://*/*"
const DOMAIN = /^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/
const PRESETS = [
  {id: "instagram", name: "Instagram", domains: ["instagram.com"]},
  {id: "x", name: "X", domains: ["x.com", "twitter.com"]},
  {id: "youtube", name: "YouTube", domains: ["youtube.com"]},
  {id: "tiktok", name: "TikTok", domains: ["tiktok.com"]},
  {id: "reddit", name: "Reddit", domains: ["reddit.com"]},
  {id: "facebook", name: "Facebook", domains: ["facebook.com"]}
]
const PRESET_DOMAINS = new Set(PRESETS.flatMap(preset => preset.domains))

const statusEl = document.querySelector("#status")
const dotEl = document.querySelector("#dot")
const protectionBtn = document.querySelector("#protection")
const hintEl = document.querySelector("#protection-hint")
const currentHostEl = document.querySelector("#current-host")
const blockCurrentBtn = document.querySelector("#block-current")
const siteCountEl = document.querySelector("#site-count")
const presetsEl = document.querySelector("#presets")
const customForm = document.querySelector("#custom-form")
const customInput = document.querySelector("#custom-input")
const customAddBtn = document.querySelector("#custom-add")
const customList = document.querySelector("#custom-list")
const noticeEl = document.querySelector("#notice")

const state = {enabled: false, sites: [], host: "", domain: "", blockedDomain: "", local: null}
const presetInputs = new Map()
let noticeTimer = 0

function normalizeDomain(value) {
  let text = String(value || "").trim().toLowerCase()
  if (!text) return ""
  try {
    if (/^[a-z][a-z0-9+.-]*:\/\//i.test(text)) text = new URL(text).hostname
  } catch { return "" }
  text = text.split("/")[0].split("?")[0].split("#")[0].replace(/:\d+$/, "")
    .replace(/^www\./, "").replace(/\.$/, "")
  return DOMAIN.test(text) ? text : ""
}

function cleanSites(list) {
  return [...new Set((Array.isArray(list) ? list : []).map(normalizeDomain).filter(Boolean))].sort()
}

async function readSites() {
  const {sites = []} = await chrome.storage.local.get({sites: []})
  return cleanSites(sites)
}

async function saveSites(list) {
  const clean = cleanSites(list)
  await chrome.storage.local.set({sites: clean})
  state.sites = clean
}

function coveringDomain(domain, sites) {
  if (!domain) return ""
  if (sites.includes(domain)) return domain
  return sites.filter(site => domain.endsWith("." + site))
    .sort((a, b) => b.length - a.length)[0] || ""
}

function presetForDomain(domain) {
  return PRESETS.find(preset => preset.domains.includes(domain)) || null
}

function siteFromTab(tab) {
  if (!tab || !tab.url) return {host: "", domain: ""}
  let url
  try { url = new URL(tab.url) } catch { return {host: "", domain: ""} }
  if (url.protocol !== "http:" && url.protocol !== "https:") return {host: "", domain: ""}
  const host = url.hostname.toLowerCase().replace(/^www\./, "").replace(/\.$/, "")
  return {host, domain: normalizeDomain(host)}
}

function setNotice(text, tone = "") {
  clearTimeout(noticeTimer)
  noticeEl.textContent = text
  noticeEl.dataset.tone = tone
  if (text) {
    noticeTimer = setTimeout(() => { noticeEl.textContent = "" }, tone === "error" ? 6000 : 2800)
  }
}

function buildPresets() {
  for (const preset of PRESETS) {
    const label = document.createElement("label")
    label.className = "preset"
    const input = document.createElement("input")
    input.type = "checkbox"
    input.id = "preset-" + preset.id
    input.dataset.preset = preset.id
    const track = document.createElement("span")
    track.className = "switch"
    track.setAttribute("aria-hidden", "true")
    const name = document.createElement("span")
    name.textContent = preset.name
    label.append(input, track, name)
    presetsEl.append(label)
    presetInputs.set(preset.id, input)
    input.addEventListener("change", async () => {
      if (!state.enabled) { render(); return }
      const sites = await readSites()
      let next
      if (input.checked) next = sites.concat(preset.domains)
      else {
        const remove = new Set(preset.domains)
        next = sites.filter(site => !remove.has(site))
      }
      await saveSites(next)
      setNotice(input.checked ? preset.name + " will be blocked." : preset.name + " is no longer blocked.")
      await refresh()
    })
  }
}

function renderPresets() {
  for (const preset of PRESETS) {
    const input = presetInputs.get(preset.id)
    input.checked = preset.domains.every(domain => state.sites.includes(domain))
    input.disabled = !state.enabled
  }
}

function renderCustomList() {
  customList.replaceChildren()
  const custom = state.sites.filter(domain => !PRESET_DOMAINS.has(domain))
  if (!custom.length) {
    const empty = document.createElement("li")
    empty.className = "empty"
    empty.textContent = "No other sites added."
    customList.append(empty)
    return
  }
  for (const domain of custom) {
    const item = document.createElement("li")
    const name = document.createElement("span")
    name.textContent = domain
    const remove = document.createElement("button")
    remove.type = "button"
    remove.className = "remove"
    remove.textContent = "Remove"
    remove.setAttribute("aria-label", "Remove " + domain)
    remove.addEventListener("click", async () => {
      if (!state.enabled) return
      await saveSites(state.sites.filter(site => site !== domain))
      setNotice("Removed " + domain + ".")
      await refresh()
    })
    item.append(name, remove)
    customList.append(item)
  }
}

function renderStatus() {
  let text, tone
  if (!state.enabled) {
    text = "Protection is off"
    tone = "off"
  } else if (!state.sites.length) {
    text = "On · choose a site below"
    tone = "warn"
  } else if (state.local === true) {
    text = "Focus in progress · guard is active"
    tone = "focus"
  } else if (state.local === false) {
    text = "Protection is on · guard is ready"
    tone = "ready"
  } else {
    text = "Protection is on · desktop app not connected"
    tone = "warn"
  }
  statusEl.textContent = text
  dotEl.dataset.tone = tone
}

function render() {
  renderStatus()

  protectionBtn.textContent = state.enabled ? "Turn off protection" : "Turn on protection"
  protectionBtn.classList.toggle("is-on", state.enabled)
  protectionBtn.setAttribute("aria-pressed", String(state.enabled))

  if (!state.enabled) {
    hintEl.textContent = "Turn on protection once, then choose the sites to close during focus."
  } else if (!state.sites.length) {
    hintEl.textContent = "Choose at least one site below to start blocking."
  } else {
    hintEl.textContent = "Changes apply right away. Start a focus session in PurrTempo."
  }

  currentHostEl.textContent = state.host || "No website open"
  if (!state.enabled || !state.domain) {
    blockCurrentBtn.disabled = true
    blockCurrentBtn.textContent = "Block this site"
    blockCurrentBtn.classList.remove("is-blocked")
    blockCurrentBtn.title = state.host && !state.domain
      ? "PurrTempo can't block this type of page."
      : state.enabled ? "Open a website tab to block it." : "Turn on protection first."
  } else if (state.blockedDomain) {
    blockCurrentBtn.disabled = false
    blockCurrentBtn.textContent = "Unblock this site"
    blockCurrentBtn.classList.add("is-blocked")
    blockCurrentBtn.title = "Stop blocking " + state.blockedDomain
  } else {
    blockCurrentBtn.disabled = false
    blockCurrentBtn.textContent = "Block this site"
    blockCurrentBtn.classList.remove("is-blocked")
    blockCurrentBtn.title = "Block " + state.domain + " during focus"
  }

  siteCountEl.textContent = state.sites.length + " on"
  renderPresets()
  customInput.disabled = !state.enabled
  customAddBtn.disabled = !state.enabled
  renderCustomList()
}

async function refresh() {
  const [all, sites, tabs, local] = await Promise.all([
    chrome.permissions.getAll(),
    readSites(),
    chrome.tabs.query({active: true, currentWindow: true}).catch(() => []),
    chrome.runtime.sendMessage("state").catch(() => null)
  ])
  state.enabled = (all.origins || []).includes(BROAD_ORIGIN)
  state.sites = sites
  const site = siteFromTab(tabs && tabs[0])
  state.host = site.host
  state.domain = site.domain
  state.blockedDomain = coveringDomain(site.domain, sites)
  state.local = local === true ? true : local === false ? false : null
  render()
}

protectionBtn.addEventListener("click", async () => {
  protectionBtn.disabled = true
  try {
    if (state.enabled) {
      await chrome.permissions.remove({origins: [BROAD_ORIGIN]})
      setNotice("Protection turned off.")
    } else {
      const granted = await chrome.permissions.request({origins: [BROAD_ORIGIN]})
      if (!granted) {
        setNotice("Permission wasn't granted. Protection is still off.", "error")
      } else {
        setNotice("Protection turned on. Pick the sites to block.")
      }
    }
  } catch {
    setNotice("Couldn't change protection. Please try again.", "error")
  } finally {
    protectionBtn.disabled = false
  }
  await refresh()
})

blockCurrentBtn.addEventListener("click", async () => {
  if (!state.enabled || !state.domain) return
  if (state.blockedDomain) {
    const covered = state.blockedDomain
    const preset = presetForDomain(covered)
    const remove = new Set(preset ? preset.domains : [covered])
    await saveSites(state.sites.filter(site => !remove.has(site)))
    setNotice("Unblocked " + covered + ".")
  } else {
    await saveSites(state.sites.concat(state.domain))
    setNotice("Blocked " + state.domain + ".")
  }
  await refresh()
})

customForm.addEventListener("submit", async event => {
  event.preventDefault()
  if (!state.enabled) return
  const domain = normalizeDomain(customInput.value)
  if (!domain) {
    setNotice("Enter a website like example.com.", "error")
    customInput.focus()
    return
  }
  const sites = await readSites()
  if (sites.includes(domain)) {
    customInput.value = ""
    setNotice(domain + " is already blocked.", "info")
  } else {
    await saveSites(sites.concat(domain))
    customInput.value = ""
    setNotice("Added " + domain + ".")
  }
  await refresh()
})

buildPresets()
refresh()
