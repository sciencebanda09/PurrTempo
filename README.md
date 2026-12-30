# PurrTempo

![Marmalade with a tiny keyboard](preview.png)

A free, open-source desktop companion for focused work. [Download a release](https://github.com/sciencebanda09/PurrTempo/releases/latest) or run from source.

## Desktop

Extract the complete archive. Open PurrTempo.exe on Windows, PurrTempo.app on macOS or ./PurrTempo on Linux. Builds are unsigned. macOS may require approval in Privacy & Security. Linux needs a graphical session, libXi, Qt system dependencies and a working audio output for sounds.

Drag the cat, click play to start, and use the three dots for settings. Its eyes follow your mouse pointer. Click the cat to pet it and trigger a heart-filled celebration. Right-click to skip, reset, hide or quit. Completed focus sessions count toward a bow tie (1), explorer scarf (3), crown (5), flower crown (7) and wizard hat (10). Select an unlocked outfit in Cat and choose from six coats. Choose Thock, Click or Cream and adjust the volume. Sound starts muted. The first task appears below the cat. Completing a task triggers a celebration. Paused phases reset if you change their duration. Closing the app stops the timer.

## Focus guard

1. Extract [PurrTempo-Guard.zip](https://github.com/sciencebanda09/PurrTempo/releases/latest/download/PurrTempo-Guard.zip) into a permanent folder or use this repository's extension directory.
2. Go to chrome://extensions or edge://extensions, enable Developer mode, choose Load unpacked and select the folder containing manifest.json.
3. Open the extension popup, add a bare domain like example.com, click Add, and choose Allow in the browser prompt. This includes subdomains. Remove entries in the popup. If you previously loaded an older copy, click Reload for the extension in chrome://extensions first.
4. Turn on Sites → Enable focus guard in PurrTempo. Start a focus session. Open a selected page and it stays visible for about three seconds while a cat walks from its keyboard to swat the close button, turns angry, and closes the tab. The desktop cat then glares for three seconds. If focus ends before the swat lands, the page stays open. Pause the timer, take a break or disable the guard to remove the guard message. Resume media manually.

This voluntary aid covers ordinary webpages after loading. It does not prevent network requests or enforce parental controls. Protected browser pages and other browsers are outside its scope. The extension only needs access to selected domains and loopback. While enabled the desktop app exposes a boolean focus signal at http://127.0.0.1:47321/focus and a local blocked signal at http://127.0.0.1:47321/blocked to local clients. The extension checks the focus signal on selected pages. No browsing history goes to PurrTempo.

## Privacy and compatibility

Tasks, preferences, position and counters are local Qt settings. No accounts or analytics. The desktop app uses activity signals without recording characters. Disable tapping under Cat to silence the animation and switch sounds.

- Windows uses raw input notifications, including releases.
- macOS checks time since the last key press. If required, allow Input Monitoring in System Settings and reopen the app.
- Linux X11 uses XInput2. Native GNOME Wayland uses desktop idle time including mouse activity. Other Wayland environments may only animate on cat clicks. Window placement, always-on-top and tray availability depend on the compositor.

## Development

Use Python 3.12 and a virtual environment. Activate it before running

    python -m pip install -r requirements.txt
    python main.py
    python -m unittest -v

Build locally with PyInstaller via python -m PyInstaller --windowed --onedir --name PurrTempo main.py. The GitHub workflow tests and builds all targets on version tags and attaches the archives and checksums to a release. Static download page files live in docs.

Contributions are welcome. Include tests for behavioral changes and screenshots for visual changes. The project code and original art use the MIT license. Dependencies retain their own licenses.
