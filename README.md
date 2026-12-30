# PurrTempo

![Marmalade with a tiny keyboard](preview.png)

A free, open-source desktop companion for focused work. [Download a release](https://github.com/sciencebanda09/PurrTempo/releases/latest) or run from source.

## Desktop

**Windows:** run `PurrTempo-Setup.exe` from the latest release, follow the installer, and leave **Launch PurrTempo** checked if you want it to open right away. The installer creates a Start Menu shortcut and needs no administrator access. A portable ZIP is attached to each release if you prefer not to install.

**macOS and Linux:** extract the complete archive and open `PurrTempo.app` (macOS) or `./PurrTempo` (Linux). Builds are unsigned. Windows may show a SmartScreen warning — choose **More info → Run anyway**. On macOS you may need to approve the app in Privacy & Security. Linux needs a graphical session, libXi, Qt system dependencies and a working audio output for sounds.

Drag the cat, click play to start, and use the three dots for settings. Its eyes follow your mouse pointer. Click the cat to pet it and trigger a heart-filled celebration. Right-click to skip, reset, hide or quit. Completed focus sessions count toward a bow tie (1), explorer scarf (3), crown (5), flower crown (7) and wizard hat (10). Select an unlocked outfit in Cat and choose from six coats. Choose Thock, Click or Cream and adjust the volume. Sound starts muted. The first task appears below the cat. Completing a task triggers a celebration. Paused phases reset if you change their duration. Closing the app stops the timer.

## Focus guard

Focus Guard is the optional browser companion for **Chrome and Microsoft Edge**. It is being prepared for the Chrome Web Store and Microsoft Edge Add-ons; store links will be added here once those listings are approved. Until then, install the package from the latest release:

1. Download [PurrTempo-Guard.zip](https://github.com/sciencebanda09/PurrTempo/releases/latest/download/PurrTempo-Guard.zip) and extract it into a permanent folder.
2. Go to `chrome://extensions` or `edge://extensions`, enable **Developer mode**, choose **Load unpacked**, and select the folder that contains `manifest.json`.
3. Open the extension popup and click **Turn on protection**, then choose **Allow** in the browser prompt. That is the only permission prompt: the site toggles and custom sites below it update your saved list without asking again.
4. Switch on any of **Instagram**, **X**, **YouTube**, **TikTok**, **Reddit**, or **Facebook**. Use **Block this site** to block the website in the current tab, or open **More options** to add any other website. Changes apply immediately.
5. In PurrTempo, turn on **Sites → Enable focus guard**, then start a focus session. Open a selected page and it stays visible for about three seconds while a cat walks from its keyboard to swat the close button, turns angry, and closes the tab. The desktop cat then glares for three seconds. If focus ends before the swat lands, the page stays open. Pause the timer, take a break or turn protection off to remove the guard message. Resume media manually.

If you already loaded an older copy of the extension, click **Reload** in `chrome://extensions` or `edge://extensions` after updating. Your saved sites are kept, and you will click **Turn on protection** once to approve the single browser permission.

The popup status line shows whether protection is on, whether focus is in progress, and whether the desktop app is connected. Turning protection off removes the browser permission and stops guarding without deleting your site list.

This voluntary aid covers ordinary webpages after loading. It does not prevent network requests or enforce parental controls. Protected browser pages and other browsers are outside its scope. The extension stores selected website domains in your browser's local storage. It requests one optional website permission (`*://*/*`) when you first turn on protection and asks the PurrTempo desktop app for a local boolean focus signal at `http://127.0.0.1:47321/focus`; a local blocked signal at `http://127.0.0.1:47321/blocked` tells the cat to glare. No browsing history or page content goes to PurrTempo. See the [privacy policy](https://sciencebanda09.github.io/PurrTempo/privacy.html).

### Publishing Focus Guard

Store-ready assets live in [`store/`](store/README.md): the upload ZIP (`store/PurrTempo-Guard.zip`), listing copy and privacy answers (`store/listing.md`), screenshots, icons, and promotional tiles. The Chrome Web Store and Edge Add-ons submissions require the project owner's developer accounts; see `store/README.md` for the exact steps and the links to update after approval.

## Privacy and compatibility

Tasks, preferences, position and counters are local Qt settings. No accounts or analytics. The desktop app uses activity signals without recording characters. Disable tapping under Cat to silence the animation and switch sounds. Read the full [privacy policy](docs/privacy.html).

- Windows uses raw input notifications, including releases.
- macOS checks time since the last key press. If required, allow Input Monitoring in System Settings and reopen the app.
- Linux X11 uses XInput2. Native GNOME Wayland uses desktop idle time including mouse activity. Other Wayland environments may only animate on cat clicks. Window placement, always-on-top and tray availability depend on the compositor.

## Development

Use Python 3.12 and a virtual environment. Activate it before running

    python -m pip install -r requirements.txt
    python main.py
    python -m unittest -v

Build locally with PyInstaller via `python -m PyInstaller --windowed --onedir --name PurrTempo main.py`. On Windows, add `--icon extension/icons/icon.ico` to brand the executable. To build the installer locally, install [Inno Setup](https://jrsoftware.org/isinfo.php) 6, run the PyInstaller build, then compile `installer/PurrTempo.iss` with `ISCC.exe` (pass `/DAppVersion=1.3.0` if the default version in the script does not match the release tag). The GitHub workflow tests and builds all targets on version tags, creates `PurrTempo-Setup.exe` on Windows, builds `PurrTempo-Guard.zip` from `extension/`, and attaches everything with checksums to a release. Static download, privacy and Focus Guard page files live in `docs`.

Contributions are welcome. Include tests for behavioral changes and screenshots for visual changes. The project code and original art use the MIT license. Dependencies retain their own licenses.
