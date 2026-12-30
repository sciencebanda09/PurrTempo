# Focus Guard store package

This folder contains everything needed to submit **PurrTempo Focus Guard** to the Chrome Web Store and Microsoft Edge Add-ons.

## Files

| File | Purpose |
| --- | --- |
| `PurrTempo-Guard.zip` | Store-ready upload package. `manifest.json` is at the ZIP root. |
| `listing.md` | Short and detailed descriptions, permission justifications, privacy answers, and reviewer test steps. |
| `screenshots/01-one-click-controls.png` | 1280 × 800 store screenshot of the simplified popup. |
| `screenshots/02-focus-guard-in-action.png` | 1280 × 800 store screenshot of the cat guard closing a blocked site. |
| `icon-300.png` | 300 × 300 store logo for Edge Partner Center. |
| `promo-440x280.png` | 440 × 280 small promotional tile for both stores. |
| `marquee-1400x560.png` | 1400 × 560 large promotional tile (optional). |

The extension's own icons live in `extension/icons/` (`16`, `32`, `48`, `128` PNGs plus `icon.ico` for the Windows installer and executable).

## Before submitting

- [ ] Create a Chrome Web Store developer account (one-time US$5 fee) and verify your contact email.
- [ ] Create a Microsoft Partner Center account (free) and register as an Edge extension publisher.
- [ ] Deploy the latest `main` branch so GitHub Pages serves `https://sciencebanda09.github.io/PurrTempo/privacy.html` and confirm the page loads.
- [ ] Check that the ZIP is current: run the packaging command below after any extension edit.
- [ ] Submit the extensions. Both stores review submissions manually, so approval is not instant.

## Chrome Web Store submission

1. Go to the [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole) and choose **Add new item**.
2. Upload `store/PurrTempo-Guard.zip`.
3. Open the **Store listing** tab and fill in the name, short description, detailed description, category, language, homepage URL, support URL, and privacy policy URL from `store/listing.md`.
4. Upload `screenshots/01-one-click-controls.png`, `screenshots/02-focus-guard-in-action.png`, and `promo-440x280.png` under the store listing assets.
5. Open **Privacy practices** and paste the single-purpose description and permission justifications from `store/listing.md`. Select **No, I am not using remote code**, complete the data-use certifications, and add the privacy policy URL.
6. Save the draft and click **Submit for review**.
7. When approved, copy the public listing URL.

## Microsoft Edge Add-ons submission

1. Go to [Microsoft Partner Center](https://partner.microsoft.com/dashboard/microsoftedge/overview) and create a new Edge extension submission.
2. Upload `store/PurrTempo-Guard.zip`.
3. Fill in the listing with the same text as Chrome, using `store/icon-300.png` as the store logo, both screenshots in `store/screenshots/`, `store/promo-440x280.png` as the small promotional tile, and `store/marquee-1400x560.png` as the large promotional tile.
4. Add the homepage, support, and privacy policy URLs from `store/listing.md`. In the certification notes, include the reviewer test steps from `store/listing.md`.
5. Submit for certification.
6. When approved, copy the public Edge Add-ons URL.

## After approval

Add the store links where users will look for them:

- `docs/index.html`: replace the manual Focus Guard setup line with two store buttons:
  - `Add to Chrome` → Chrome Web Store URL
  - `Add to Edge` → Microsoft Edge Add-ons URL
  Keep the `Setup guide` link as a secondary fallback for manual installs.
- `README.md`: replace the "Store status" line under **Focus guard** with the two store links.
- `RELEASE.md` / next GitHub release: mention that Focus Guard is now available from both stores.
- Record the live links and verification date below.

### Live store links

| Store | URL | Checked |
| --- | --- | --- |
| Chrome Web Store | Not published yet | — |
| Microsoft Edge Add-ons | Not published yet | — |

## Rebuilding after extension changes

From the repository root on Windows PowerShell:

```powershell
Compress-Archive -Path extension\* -DestinationPath store\PurrTempo-Guard.zip -Force
```

On macOS or Linux:

```bash
(cd extension && zip -r ../store/PurrTempo-Guard.zip .)
```

Then verify that `manifest.json` is at the root of the archive and that the version in `extension/manifest.json` is higher than the previously submitted store version.
