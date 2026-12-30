async function display() {
  const list = document.querySelector("section")
  list.replaceChildren()
  const {origins} = await chrome.permissions.getAll()
  for (const origin of origins.filter(o => o.startsWith("*://*."))) {
    const row = document.createElement("div")
    row.textContent = origin.slice(6, -2)
    const button = document.createElement("button")
    button.textContent = "Remove"
    button.onclick = async () => {
      await chrome.permissions.remove({origins:[origin]})
      await display()
    }
    row.append(button)
    list.append(row)
  }
}
const statusLine = document.querySelector("#status")
document.querySelector("form").onsubmit = async event => {
  event.preventDefault()
  const input = document.querySelector("input")
  const host = input.value.trim().toLowerCase()
  if (!/^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/.test(host)) {
    statusLine.textContent = "Enter a domain like example.com"
    return
  }
  const origin = "*://*." + host + "/*"
  if (await chrome.permissions.request({origins:[origin]})) {
    input.value = ""
    await display()
  }
}
display()
chrome.runtime.sendMessage("state").then(state => {
  statusLine.textContent = state == null ? "Desktop guard offline" :
    state ? "Focus in progress" : "Connected • sites available"
})
