(() => {
  if (globalThis.purrInstalled) return
  globalThis.purrInstalled = true
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches
  const dialog = document.createElement("dialog")
  dialog.dataset.purrGuard = "angry-cat"
  dialog.setAttribute("role", "alertdialog")
  dialog.setAttribute("aria-label", "Focus mode. PurrTempo is closing this tab.")
  dialog.style.cssText = "all:initial;position:fixed;inset:0;display:block;width:100vw;height:100vh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:transparent;overflow:hidden;pointer-events:none;"
  const backdrop = document.createElement("style")
  backdrop.textContent = "dialog[data-purr-guard]::backdrop{background:transparent!important}"
  const host = document.createElement("div")
  host.style.cssText = "display:block;width:100%;height:100%;"
  dialog.append(host)
  const root = host.attachShadow({mode:"closed"})
  root.innerHTML = `
    <style>
      :host { display:block; width:100%; height:100%; }
      * { box-sizing:border-box; }
      .scene {
        display:block; width:100vw; height:100vh; overflow:visible;
        pointer-events:none;
      }
      .catwalk { animation:walk 3200ms cubic-bezier(.35,.05,.35,1) both; }
      .catbob { animation:bob 3200ms ease-in-out both; }
      .calm { animation:calm 3200ms linear both; }
      .angry { opacity:0; animation:angry 3200ms linear both; }
      .anger { opacity:0; animation:anger 3200ms linear both; }
      .keyboard { animation:keyboardfade 3200ms linear both; }
      .xbutton { transform-box:view-box; transform-origin:868px 150px; animation:hit 3200ms ease-in-out both; }
      .pressarm { opacity:0; transform-box:view-box; transform-origin:776px 184px; animation:press 3200ms ease-in-out both; }
      .vein { opacity:0; animation:vein 3200ms linear both; }
      @keyframes walk {
        0%,14% { transform:translate(188px,302px) rotate(0deg); }
        20% { transform:translate(232px,284px) rotate(-2deg); }
        28% { transform:translate(304px,252px) rotate(2deg); }
        36% { transform:translate(378px,218px) rotate(-2deg); }
        44% { transform:translate(450px,180px) rotate(2deg); }
        52% { transform:translate(518px,134px) rotate(-2deg); }
        60% { transform:translate(566px,86px) rotate(2deg); }
        68% { transform:translate(600px,40px) rotate(0deg); }
        85% { transform:translate(600px,40px) rotate(0deg); }
        88% { transform:translate(596px,40px) rotate(-1.6deg); }
        92% { transform:translate(604px,40px) rotate(1.6deg); }
        96% { transform:translate(597px,40px) rotate(-1deg); }
        100% { transform:translate(600px,40px) rotate(0deg); }
      }
      @keyframes bob {
        0%,14% { transform:translateY(0) rotate(0deg); }
        18.5% { transform:translateY(-16px) rotate(-3deg); }
        23% { transform:translateY(0) rotate(1.5deg); }
        27.5% { transform:translateY(-16px) rotate(3deg); }
        32% { transform:translateY(0) rotate(-1.5deg); }
        36.5% { transform:translateY(-16px) rotate(-3deg); }
        41% { transform:translateY(0) rotate(1.5deg); }
        45.5% { transform:translateY(-16px) rotate(3deg); }
        50% { transform:translateY(0) rotate(-1.5deg); }
        54.5% { transform:translateY(-16px) rotate(-3deg); }
        59% { transform:translateY(0) rotate(1.5deg); }
        63.5% { transform:translateY(-16px) rotate(3deg); }
        68%,72% { transform:translateY(0) rotate(0deg); }
        79% { transform:translateY(-6px) rotate(-2deg); }
        82% { transform:translateY(2px) rotate(2deg); }
        85%,100% { transform:translateY(0) rotate(0deg); }
      }
      @keyframes calm {
        0%,78% { opacity:1; }
        88%,100% { opacity:0; }
      }
      @keyframes angry {
        0%,78% { opacity:0; }
        88%,100% { opacity:1; }
      }
      @keyframes anger {
        0%,82% { opacity:0; transform:scale(.7); }
        88% { opacity:.95; transform:scale(1.12); }
        94%,100% { opacity:.9; transform:scale(1); }
      }
      @keyframes keyboardfade {
        0%,14% { opacity:1; }
        24%,100% { opacity:0; }
      }
      @keyframes press {
        0%,68% { opacity:0; transform:rotate(42deg) scale(.75); }
        73% { opacity:1; transform:rotate(8deg) scale(1.02); }
        78% { opacity:1; transform:rotate(0deg) translate(12px,5px) scale(1); }
        82% { opacity:1; transform:rotate(0deg) translate(0,0) scale(1); }
        90%,100% { opacity:0; transform:rotate(20deg) scale(.9); }
      }
      @keyframes hit {
        0%,74% { transform:scale(1) rotate(0deg); }
        80% { transform:scale(.7) rotate(-10deg); }
        86% { transform:scale(1.14) rotate(6deg); }
        92%,100% { transform:scale(1) rotate(0deg); }
      }
      @keyframes vein {
        0%,82% { opacity:0; }
        88%,100% { opacity:1; }
      }
      @media (prefers-reduced-motion:reduce) {
        .catwalk,.catbob,.calm,.angry,.anger,.keyboard,.xbutton,.pressarm,.vein { animation:none; }
        .catwalk { transform:translate(600px,40px); }
        .calm,.keyboard { opacity:0; }
        .angry,.anger,.pressarm,.vein { opacity:1; }
        .pressarm { transform:translate(12px,5px); }
        .xbutton { transform:scale(.86); }
      }
    </style>
    <svg class="scene" viewBox="0 0 1000 620" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Angry cat walking to close this tab">
      <defs>
        <radialGradient id="glow" cx="50%" cy="50%" r="50%">
          <stop offset="0" stop-color="#ff5d73" stop-opacity=".32"/>
          <stop offset="1" stop-color="#ff5d73" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <g class="xbutton">
        <circle cx="868" cy="150" r="108" fill="url(#glow)"/>
        <circle cx="868" cy="158" r="48" fill="#1e1a2a" opacity=".45"/>
        <circle cx="868" cy="150" r="46" fill="#ff6b86" stroke="#302638" stroke-width="7"/>
        <circle cx="868" cy="150" r="35" fill="none" stroke="#ffd3dc" stroke-width="3.5" opacity=".55"/>
        <path d="M850 132 L886 168 M886 132 L850 168" fill="none" stroke="#fff5df" stroke-width="12" stroke-linecap="round"/>
        <g transform="translate(868 222)">
          <rect x="-45" y="-14" width="90" height="28" rx="14" fill="#292437" opacity=".86"/>
          <text x="0" y="5" text-anchor="middle" fill="#fff5df" font-family="system-ui,Segoe UI,sans-serif" font-size="14" font-weight="700">close tab</text>
        </g>
      </g>
      <g class="catwalk">
        <g class="catbob">
          <ellipse cx="110" cy="219" rx="72" ry="10" fill="#14111e" opacity=".26"/>
          <g stroke="#302638" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M168 188 Q224 198 218 150 Q214 132 199 138 Q188 144 196 156 Q204 172 168 174" fill="#ffb666"/>
            <path d="M205 150l12 4M202 162l12 3" stroke="#e98542" stroke-width="7" fill="none"/>
            <path d="M58 214 Q42 146 110 136 Q178 146 162 214Z" fill="#ffb666"/>
            <path d="M84 214 Q86 174 110 168 Q134 174 136 214Z" fill="#fff5df" stroke="none"/>
            <ellipse cx="82" cy="211" rx="18" ry="12" fill="#fff5df"/>
            <ellipse cx="138" cy="211" rx="18" ry="12" fill="#fff5df"/>
            <g fill="#ff9bb5" stroke="none">
              <ellipse cx="82" cy="213" rx="5" ry="3.6"/>
              <circle cx="73" cy="206" r="2.5"/><circle cx="82" cy="203" r="2.5"/><circle cx="91" cy="206" r="2.5"/>
              <ellipse cx="138" cy="213" rx="5" ry="3.6"/>
              <circle cx="129" cy="206" r="2.5"/><circle cx="138" cy="203" r="2.5"/><circle cx="147" cy="206" r="2.5"/>
            </g>
            <path d="M42 66 L36 18 Q37 8 48 14 L82 38 Z" fill="#ffb666"/>
            <path d="M178 66 L184 18 Q183 8 172 14 L138 38 Z" fill="#ffb666"/>
            <path d="M48 54 L45 30 Q54 33 66 44 Z M172 54 L175 30 Q166 33 154 44 Z" fill="#ff928b" stroke="none"/>
            <path d="M28 82 Q22 132 70 144 Q110 152 150 144 Q198 132 192 82 Q198 38 168 42 Q140 26 110 26 Q80 26 52 42 Q22 38 28 82 Z" fill="#ffb666"/>
            <g stroke="none" fill="#e98542">
              <path d="M94 28 Q100 54 106 28Z"/>
              <path d="M107 26 Q113 62 120 26Z"/>
              <path d="M122 28 Q128 54 134 28Z"/>
            </g>
            <path d="M70 114 Q86 100 101 101 Q110 85 119 101 Q134 100 150 114 Q134 126 119 120 Q114 130 110 123 Q106 130 101 120 Q86 126 70 114Z" fill="#fff5df" stroke="none"/>
            <g stroke="none" fill="#ff8fae" opacity=".58">
              <ellipse cx="52" cy="108" rx="12" ry="5"/>
              <ellipse cx="168" cy="108" rx="12" ry="5"/>
            </g>
            <path d="M42 100 Q24 96 8 94 M42 111 Q24 112 8 116 M178 100 Q196 96 212 94 M178 111 Q196 112 212 116" fill="none" stroke-width="4"/>
            <g class="calm">
              <ellipse cx="82" cy="86" rx="8" ry="10" fill="#302638" stroke="none"/>
              <circle cx="79" cy="82" r="2.8" fill="#fff" stroke="none"/>
              <ellipse cx="138" cy="86" rx="8" ry="10" fill="#302638" stroke="none"/>
              <circle cx="135" cy="82" r="2.8" fill="#fff" stroke="none"/>
              <path d="M105 99 H115 L110 105Z" fill="#ff7e9d" stroke-width="3"/>
              <path d="M110 105 Q106 113 99 109 M110 105 Q114 113 121 109" fill="none" stroke-width="2.8"/>
            </g>
            <g class="angry">
              <ellipse cx="82" cy="88" rx="7.5" ry="9" fill="#302638" stroke="none"/>
              <circle cx="79" cy="85" r="2.6" fill="#fff" stroke="none"/>
              <ellipse cx="138" cy="88" rx="7.5" ry="9" fill="#302638" stroke="none"/>
              <circle cx="135" cy="85" r="2.6" fill="#fff" stroke="none"/>
              <path d="M62 72 L92 84 M158 72 L128 84" fill="none" stroke-width="5.5"/>
              <path d="M105 99 H115 L110 105Z" fill="#ff7e9d" stroke-width="3"/>
              <path d="M100 119 Q110 108 120 119" fill="none" stroke-width="4"/>
            </g>
            <g class="anger" fill="none" stroke="#ff5d73" stroke-width="5" stroke-linecap="round">
              <path d="M164 28 Q170 28 171 34 M175 37 Q175 43 169 44 M162 47 Q156 47 155 41 M151 38 Q151 32 157 31"/>
              <path d="M30 24l6 9 M19 40l10 5"/>
            </g>
          </g>
        </g>
      </g>
      <g class="keyboard" stroke="#302638" stroke-width="6" stroke-linejoin="round">
        <rect x="190" y="508" width="232" height="48" rx="14" fill="#797097"/>
        <g fill="#e3dcff" stroke="none">
          <rect x="204" y="516" width="24" height="8" rx="3"/><rect x="234" y="516" width="24" height="8" rx="3"/>
          <rect x="264" y="516" width="24" height="8" rx="3"/><rect x="294" y="516" width="24" height="8" rx="3"/>
          <rect x="324" y="516" width="24" height="8" rx="3"/><rect x="354" y="516" width="24" height="8" rx="3"/>
          <rect x="384" y="516" width="24" height="8" rx="3"/>
          <rect x="202" y="530" width="20" height="8" rx="3"/><rect x="228" y="530" width="20" height="8" rx="3"/>
          <rect x="254" y="530" width="86" height="8" rx="3"/>
          <rect x="346" y="530" width="20" height="8" rx="3"/><rect x="372" y="530" width="20" height="8" rx="3"/>
          <rect x="398" y="530" width="18" height="8" rx="3"/>
        </g>
        <path d="M306 546C300 542 302 539 306 542C310 539 312 542 306 546Z" fill="#ff9bb5" stroke="none"/>
      </g>
      <g class="pressarm">
        <path d="M776 184 Q812 174 838 160" fill="none" stroke="#302638" stroke-width="38" stroke-linecap="round"/>
        <path d="M776 184 Q812 174 838 160" fill="none" stroke="#ffb666" stroke-width="26" stroke-linecap="round"/>
        <g transform="translate(850 156) rotate(-18)">
          <ellipse rx="22" ry="18" fill="#fff5df" stroke="#302638" stroke-width="6"/>
          <ellipse cx="0" cy="5" rx="8" ry="6" fill="#ff9bb5"/>
          <circle cx="-11" cy="-5" r="3.5" fill="#ff9bb5"/>
          <circle cx="0" cy="-9" r="3.5" fill="#ff9bb5"/>
          <circle cx="11" cy="-5" r="3.5" fill="#ff9bb5"/>
        </g>
      </g>
    </svg>`
  dialog.addEventListener("cancel", event => event.preventDefault())
  let closeTimer = 0
  let notifyTimer = 0
  let closing = false
  function clear() {
    clearTimeout(closeTimer)
    clearTimeout(notifyTimer)
    closeTimer = notifyTimer = 0
    closing = false
    if (dialog.open) dialog.close()
    dialog.remove()
    backdrop.remove()
  }
  function pauseMedia() {
    document.querySelectorAll("video,audio").forEach(media => {
      try { media.pause() } catch {}
    })
  }
  function notifyBlocked() {
    notifyTimer = 0
    if (!closing) return
    try {
      chrome.runtime.sendMessage({type:"blocked"}).catch(() => {})
    } catch {}
  }
  function requestClose() {
    closeTimer = 0
    if (!closing) return
    try {
      chrome.runtime.sendMessage({type:"closeTab"}).then(ok => {
        if (!ok) closing = false
      }, () => { closing = false })
    } catch { closing = false }
  }
  function block() {
    if (!dialog.isConnected) {
      if (!backdrop.isConnected) (document.head || document.documentElement).append(backdrop)
      document.body.append(dialog)
      dialog.showModal()
    }
    pauseMedia()
    if (!closing) {
      closing = true
      notifyTimer = setTimeout(notifyBlocked, reduced ? 150 : 2500)
      closeTimer = setTimeout(requestClose, reduced ? 650 : 3150)
    }
  }
  async function check() {
    try {
      if (!chrome.runtime.id) return clear()
      const active = await chrome.runtime.sendMessage("state")
      if (!active) clear()
      else if (document.body) block()
    } catch { clear() }
    setTimeout(check, document.hidden ? 5000 : 1000)
  }
  check()
})()
