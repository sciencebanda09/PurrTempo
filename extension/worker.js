async function sync() {
  const {origins} = await chrome.permissions.getAll()
  const matches = origins.filter(o => o.startsWith("*://*."))
  const existing = await chrome.scripting.getRegisteredContentScripts()
  if (existing.length) await chrome.scripting.unregisterContentScripts()
  if (!matches.length) return
  await chrome.scripting.registerContentScripts([{
    id:"guard", matches, js:["guard.js"], runAt:"document_start"
  }])
  for (const tab of await chrome.tabs.query({url:matches})) {
    await chrome.scripting.executeScript({target:{tabId:tab.id}, files:["guard.js"]}).catch(()=>{})
  }
}
chrome.permissions.onAdded.addListener(sync)
chrome.permissions.onRemoved.addListener(sync)
chrome.runtime.onInstalled.addListener(sync)
chrome.runtime.onStartup.addListener(sync)

async function state(sender) {
  if (sender.tab && /^https?:/i.test(sender.url || "") && !await chrome.permissions.contains({
    origins:[new URL(sender.url).origin + "/*"]
  })) return false
  const response = await fetch("http://127.0.0.1:47321/focus", {
    cache:"no-store", signal:AbortSignal.timeout(1250), redirect:"error"
  })
  return (await response.json()) === true
}

async function notifyBlocked(sender) {
  if (!await state(sender)) return false
  try {
    const response = await fetch("http://127.0.0.1:47321/blocked", {
      cache:"no-store", signal:AbortSignal.timeout(1250), redirect:"error"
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
    state(sender).then(respond, () => respond(null))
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
