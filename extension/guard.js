(() => {
  if (globalThis.purrInstalled) return
  globalThis.purrInstalled = true
  const dialog = document.createElement("dialog")
  dialog.style.cssText = "all:initial;position:fixed;inset:0;display:grid;place-content:center;width:100vw;height:100vh;background:#292437;color:#fff5df;text-align:center;font:20px system-ui;"
  const host = document.createElement("div")
  dialog.append(host)
  const root = host.attachShadow({mode:"closed"})
  root.innerHTML = "<div style='font-size:54px;color:#a1efcf'>=^•ﻌ•^=</div><h1>Save this for your break</h1><p>Pause PurrTempo to return to this page.</p>"
  dialog.addEventListener("cancel", event => event.preventDefault())
  function clear() {
    dialog.close()
    dialog.remove()
  }
  async function check() {
    try {
      if (!chrome.runtime.id) return clear()
      const active = await chrome.runtime.sendMessage("state")
      if (!active) clear()
      else if (document.body && !dialog.isConnected) {
        document.body.append(dialog)
        dialog.showModal()
        document.querySelectorAll("video,audio").forEach(media => media.pause())
      }
    } catch { clear() }
    setTimeout(check, document.hidden ? 5000 : 1000)
  }
  check()
})()

