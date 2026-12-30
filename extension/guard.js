(() => {
  if (globalThis.purrInstalled) return
  globalThis.purrInstalled = true
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches
  const dialog = document.createElement("dialog")
  dialog.dataset.purrGuard = "angry-cat"
  dialog.setAttribute("role", "alertdialog")
  dialog.setAttribute("aria-label", "Focus mode. PurrTempo is closing this tab.")
  dialog.style.cssText = "all:initial;position:fixed;inset:0;display:block;width:100vw;height:100vh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#292437;overflow:hidden;"
  const host = document.createElement("div")
  host.style.cssText = "display:block;width:100%;height:100%;"
  dialog.append(host)
  const root = host.attachShadow({mode:"closed"})
  root.innerHTML = `
    <style>
      :host { display:block; width:100%; height:100%; }
      * { box-sizing:border-box; }
      .wrap {
        width:100%; height:100%; display:flex; flex-direction:column; align-items:center;
        justify-content:center; gap:6px; padding:28px; text-align:center; color:#fff5df;
        font:20px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;
        background:radial-gradient(circle at 50% 34%,#473862 0%,#292437 56%,#1b1727 100%);
      }
      .pill {
        font-size:13px; font-weight:800; letter-spacing:.16em; text-transform:uppercase;
        color:#a1efcf; border:1px solid #a1efcf55; border-radius:999px; padding:7px 14px;
      }
      .scene { width:min(720px,92vw); height:auto; max-height:56vh; margin:4px 0 -4px; overflow:visible; }
      h1 { margin:0; font-size:clamp(30px,5.6vw,54px); line-height:1.05; letter-spacing:-.045em; }
      p { margin:4px 0 0; max-width:430px; color:#d8caed; font-size:clamp(15px,2.2vw,19px); }
      small { color:#a99bc4; font-size:12px; letter-spacing:.04em; margin-top:8px; }
      .cat {
        transform-box:view-box; transform-origin:280px 380px;
        animation:fume 650ms ease-in-out 2 both;
      }
      .vein {
        transform-box:view-box; transform-origin:394px 106px;
        animation:pulse 380ms ease-in-out infinite alternate;
      }
      .swat {
        transform-box:view-box; transform-origin:372px 332px;
        animation:swat 1300ms cubic-bezier(.2,.75,.25,1) both;
      }
      .xbutton {
        transform-box:view-box; transform-origin:620px 158px;
        animation:hit 1300ms ease-in-out both;
      }
      @keyframes fume {
        0%,100% { transform:rotate(0deg); }
        30% { transform:rotate(-1.6deg); }
        70% { transform:rotate(1.6deg); }
      }
      @keyframes pulse {
        from { transform:scale(1); opacity:.82; }
        to { transform:scale(1.22); opacity:1; }
      }
      @keyframes swat {
        0% { transform:rotate(42deg) translate(0,20px); opacity:0; }
        10% { opacity:1; }
        38% { transform:rotate(0deg) translate(0,0); opacity:1; }
        48% { transform:rotate(2deg) translate(10px,8px); opacity:1; }
        56% { transform:rotate(0deg) translate(0,0); opacity:1; }
        72% { transform:rotate(0deg) translate(0,0); opacity:1; }
        94%,100% { transform:rotate(34deg) translate(0,16px); opacity:0; }
      }
      @keyframes hit {
        0%,38% { transform:scale(1) rotate(0deg); }
        48% { transform:scale(.72) rotate(-10deg); }
        57% { transform:scale(1.14) rotate(6deg); }
        67% { transform:scale(.96) rotate(-2deg); }
        76%,100% { transform:scale(1) rotate(0deg); }
      }
      @media (max-width:560px) {
        .wrap { padding:18px; }
        .scene { max-height:48vh; }
      }
      @media (prefers-reduced-motion:reduce) {
        .cat,.vein,.swat,.xbutton { animation:none; }
        .swat { transform:translate(10px,8px); }
        .xbutton { transform:scale(.86); }
      }
    </style>
    <div class="wrap">
      <div class="pill">PurrTempo Focus Guard</div>
      <svg class="scene" viewBox="0 0 760 410" role="img" aria-label="An angry cat swatting a close button">
        <defs>
          <radialGradient id="glow" cx="50%" cy="50%" r="50%">
            <stop offset="0" stop-color="#ff5d73" stop-opacity=".3"/>
            <stop offset="1" stop-color="#ff5d73" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <circle cx="620" cy="160" r="128" fill="url(#glow)"/>
        <ellipse cx="340" cy="396" rx="250" ry="16" fill="#14111e" opacity=".55"/>
        <g class="cat" stroke="#302638" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
          <path d="M190 350 Q90 365 102 292 Q110 260 135 268 Q156 276 143 298 Q132 324 195 322" fill="#ffb666"/>
          <path d="M115 295l24 -5M118 314l22 -1" stroke="#e98542" stroke-width="11" fill="none"/>
          <path d="M172 396 Q160 286 280 272 Q400 286 388 396Z" fill="#ffb666"/>
          <path d="M232 396 Q238 340 280 332 Q322 340 328 396Z" fill="#fff5df" stroke="none"/>
          <path d="M163 138 L156 54 Q155 40 170 47 L222 88Z" fill="#ffb666"/>
          <path d="M397 138 L404 54 Q405 40 390 47 L338 88Z" fill="#ffb666"/>
          <path d="M171 112 L168 72 Q177 76 196 96Z M389 112 L392 72 Q383 76 364 96Z" fill="#ff928b" stroke="none"/>
          <path d="M142 185 Q130 270 215 285 Q280 298 345 285 Q430 270 418 185 Q432 108 386 110 Q335 84 280 84 Q225 84 174 110 Q128 108 142 185Z" fill="#ffb666"/>
          <g stroke="none" fill="#e98542">
            <path d="M240 86 Q248 132 258 86Z"/>
            <path d="M268 82 Q280 140 292 82Z"/>
            <path d="M302 86 Q312 132 320 86Z"/>
          </g>
          <path d="M190 242 Q220 218 252 220 Q280 178 308 220 Q340 218 370 242 Q338 264 308 252 Q294 272 280 258 Q266 272 252 252 Q222 264 190 242Z" fill="#fff5df" stroke="none"/>
          <g stroke="none">
            <ellipse cx="226" cy="183" rx="17" ry="20" fill="#302638"/>
            <circle cx="219" cy="176" r="6.2" fill="#fff"/>
            <ellipse cx="334" cy="183" rx="17" ry="20" fill="#302638"/>
            <circle cx="327" cy="176" r="6.2" fill="#fff"/>
          </g>
          <g stroke="none" fill="#ff8fae" opacity=".6">
            <ellipse cx="170" cy="220" rx="24" ry="10"/>
            <ellipse cx="390" cy="220" rx="24" ry="10"/>
          </g>
          <path d="M188 142 L252 168 M372 142 L308 168" fill="none" stroke-width="11"/>
          <path d="M270 200 H290 L280 211Z" fill="#ff7e9d" stroke-width="5"/>
          <path d="M246 236 Q280 206 314 236" fill="none" stroke-width="8.5"/>
          <path d="M280 212 L280 222" fill="none" stroke-width="5"/>
          <path d="M152 202 Q118 194 88 190 M152 222 Q118 224 86 232 M408 202 Q442 194 472 190 M408 222 Q442 224 474 232" fill="none" stroke-width="6.5"/>
        </g>
        <g class="vein" fill="none" stroke="#ff5d73" stroke-width="8" stroke-linecap="round">
          <path d="M395 90 Q404 90 406 99 M411 104 Q411 113 402 115 M392 119 Q383 119 381 110 M376 105 Q376 96 385 94"/>
        </g>
        <path d="M140 74l10 18 M122 112l19 8" stroke="#ff5d73" stroke-width="7" stroke-linecap="round" fill="none"/>
        <g class="xbutton">
          <circle cx="620" cy="168" r="58" fill="#1e1a2a" opacity=".55"/>
          <circle cx="620" cy="158" r="56" fill="#ff6b86" stroke="#302638" stroke-width="9"/>
          <circle cx="620" cy="158" r="43" fill="none" stroke="#ffd3dc" stroke-width="4" opacity=".55"/>
          <path d="M599 137 L641 179 M641 137 L599 179" fill="none" stroke="#fff5df" stroke-width="14" stroke-linecap="round"/>
        </g>
        <g class="swat">
          <path d="M372 332 Q468 338 520 268 Q552 224 590 184" fill="none" stroke="#302638" stroke-width="62" stroke-linecap="round"/>
          <path d="M372 332 Q468 338 520 268 Q552 224 590 184" fill="none" stroke="#ffb666" stroke-width="44" stroke-linecap="round"/>
          <path d="M480 318l6 22M512 284l14 16M542 246l17 10" stroke="#e98542" stroke-width="9" stroke-linecap="round" fill="none"/>
          <g transform="translate(602 172) rotate(-32)">
            <ellipse rx="38" ry="32" fill="#fff5df" stroke="#302638" stroke-width="9"/>
            <ellipse cx="0" cy="10" rx="14" ry="10" fill="#ff9bb5"/>
            <circle cx="-20" cy="-10" r="6" fill="#ff9bb5"/>
            <circle cx="0" cy="-17" r="6" fill="#ff9bb5"/>
            <circle cx="20" cy="-10" r="6" fill="#ff9bb5"/>
          </g>
        </g>
      </svg>
      <h1>Focus mode!</h1>
      <p>PurrTempo swatted that tab away. Back to your task.</p>
      <small>Closing this tab…</small>
    </div>`
  dialog.addEventListener("cancel", event => event.preventDefault())
  let timer = 0
  let closing = false
  function clear() {
    clearTimeout(timer)
    timer = 0
    closing = false
    if (dialog.open) dialog.close()
    dialog.remove()
  }
  function pauseMedia() {
    document.querySelectorAll("video,audio").forEach(media => {
      try { media.pause() } catch {}
    })
  }
  function requestClose() {
    timer = 0
    if (!closing) return
    try {
      chrome.runtime.sendMessage({type:"closeTab"}).then(ok => {
        if (!ok) closing = false
      }, () => { closing = false })
    } catch { closing = false }
  }
  function block() {
    if (!dialog.isConnected) {
      document.body.append(dialog)
      dialog.showModal()
    }
    pauseMedia()
    if (!closing) {
      closing = true
      try {
        chrome.runtime.sendMessage({type:"blocked"}).catch(() => {})
      } catch {}
      timer = setTimeout(requestClose, reduced ? 650 : 1400)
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
