# PurrTempo Focus Guard — store listing copy

Copy these fields into the Chrome Web Store Developer Dashboard and Microsoft Partner Center. Replace nothing with a placeholder — the URLs below are live as soon as GitHub Pages deploys this repository.

## Store listing fields

| Field | Value |
| --- | --- |
| Extension name | `PurrTempo Focus Guard` |
| Short description | `Pause distracting sites during PurrTempo focus sessions. Pick the sites, turn on protection, and let the cat close them.` |
| Category | Productivity |
| Language | English |
| Homepage URL | `https://sciencebanda09.github.io/PurrTempo/` |
| Privacy policy URL | `https://sciencebanda09.github.io/PurrTempo/privacy.html` |
| Support URL | `https://github.com/sciencebanda09/PurrTempo/issues` |
| Pricing | Free |
| Package to upload | `store/PurrTempo-Guard.zip` (or the newest `PurrTempo-Guard.zip` from a GitHub release) |

The short description is 120 characters, under Chrome's 132-character limit.

## Detailed description

```
Focus Guard is the browser companion for PurrTempo, the tiny desktop cat that keeps your focus timer.

When a PurrTempo focus session is running, open a website you chose to pause and the cat walks over, swats the tab shut, and glares for a moment. Simple.

WHAT YOU CAN DO
• Turn on protection with one browser permission.
• Flip on Instagram, X, YouTube, TikTok, Reddit, or Facebook with one tap each.
• Use "Block this site" on whatever website is open in the current tab.
• Add any other website under "More options". Subdomains are included.
• Turn protection off whenever you like.

HOW IT WORKS
1. Install the free PurrTempo desktop app and enable Focus Guard under Sites.
2. Install this extension and click "Turn on protection". Allow access when your browser asks. That single permission covers every site you choose later, so there are no repeated permission prompts.
3. Switch on the sites you want to pause.
4. Start a focus session in PurrTempo. If you open a blocked site during focus, the page stays visible for a moment, then the cat swats the close button and the tab closes after about three seconds. If focus ends first, the tab stays open.

GOOD TO KNOW
• Focus Guard is a gentle, voluntary aid for ordinary websites. It does not block network requests, enforce parental controls, or work on protected browser pages.
• The desktop app must be running with focus active for tabs to close. While protection is on, the popup tells you if the desktop app is not connected.
• The desktop app is available for Windows, macOS, and Linux at https://sciencebanda09.github.io/PurrTempo/

PRIVACY
No accounts, no analytics, no ads. Your selected sites are stored locally in your browser. The extension checks only a local signal from the PurrTempo desktop app on your own computer. It does not collect or transmit browsing history, page content, or personal information. Read the full policy at https://sciencebanda09.github.io/PurrTempo/privacy.html

PurrTempo is free and open source under the MIT license.
```

## Chrome Web Store — Privacy practices tab

**Single purpose description**

```
Focus Guard closes websites the user has selected while a PurrTempo focus session is active, using a local signal from the PurrTempo desktop app.
```

**Permission justifications**

| Permission | Justification |
| --- | --- |
| `storage` | Stores the user's selected website list locally in the browser. |
| `scripting` | Registers and injects the guard overlay on the website domains the user selected while protection is on. |
| `activeTab` | Reads the current tab's address when the user opens the popup so "Block this site" can offer to block that website. |
| Host permission `http://127.0.0.1/*` | Calls the PurrTempo desktop app's loopback-only focus signal at `127.0.0.1:47321` to check whether focus is active and to report a blocked tab. |
| Optional host permission `*://*/*` | Requested once when the user clicks "Turn on protection". It lets the extension register and inject its guard script on the specific sites the user chooses, including tabs already open. It is not used to collect browsing history. |

**Remote code**

Select **No, I am not using remote code.** All JavaScript is included in the extension package. There is no `eval`, no remote script loading, and no external service.

**Data usage**

This extension does not collect or use any of the listed categories of user data. Selected websites are stored only on the user's device and are never transmitted to the developer or a third party. Complete the three certification checkboxes (data is not sold, not used for unrelated purposes, not used for creditworthiness) and submit the privacy policy URL above.

**Test instructions for reviewers (if asked)**

```
1. Install the free PurrTempo desktop app from https://sciencebanda09.github.io/PurrTempo/ and enable Focus Guard under Sites.
2. Install this extension, open the popup, click "Turn on protection", and allow website access.
3. Turn on Instagram (or click "Block this site" while on any http/https site).
4. Start a focus session in PurrTempo.
5. Open the selected site in a new tab. The page remains visible for about three seconds while a cat walks over and swats a close button, then the tab closes and the desktop cat glares.
The extension's only network requests are to http://127.0.0.1:47321 on the local machine.
```

## Microsoft Edge Add-ons — Partner Center fields

Use the same name, short description, detailed description, category (Productivity), language, website URL, privacy policy URL, and support URL as above.

- **Store logo:** `store/icon-300.png` (300 × 300 PNG)
- **Screenshots:** both files in `store/screenshots/` (1280 × 800 PNG)
- **Small promotional tile:** `store/promo-440x280.png` (440 × 280 PNG)
- **Large promotional tile (optional):** `store/marquee-1400x560.png` (1400 × 560 PNG)
- **Additional notes for certification:** use the same test instructions as for Chrome. The extension's only host permission is the localhost signal and the optional `*://*/*` permission requested when the user turns protection on.
- **Package:** `store/PurrTempo-Guard.zip`

## After approval

1. Copy the public Chrome Web Store URL (format `https://chromewebstore.google.com/detail/<slug>/<extension-id>`).
2. Copy the public Edge Add-ons URL (format `https://microsoftedge.microsoft.com/addons/detail/<slug>/<product-id>`).
3. Add both links to `docs/index.html`, `README.md`, and the next release notes. Do not add placeholder store links before the listings are actually approved.
4. In `store/README.md`, record the live URLs and the date they were checked.

## Rebuilding the store ZIP

After changing anything in `extension/`, rebuild the package from the repository root.

Windows PowerShell:

```powershell
Compress-Archive -Path extension\* -DestinationPath store\PurrTempo-Guard.zip -Force
```

macOS or Linux:

```bash
(cd extension && zip -r ../store/PurrTempo-Guard.zip .)
```

The `manifest.json` must sit at the root of the ZIP, not inside an `extension/` folder. The CI release workflow also builds `PurrTempo-Guard.zip` from the tag's extension files.
