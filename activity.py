"""Use keyboard activity signals without decoding keys."""
import sys
import ctypes as c

if sys.platform == "win32":
    from ctypes import wintypes as w
    from PySide6.QtCore import QAbstractNativeEventFilter

    class Device(c.Structure):
        _fields_ = [("page", w.USHORT), ("usage", w.USHORT),
                    ("flags", w.DWORD), ("target", w.HWND)]

    class Keyboard(QAbstractNativeEventFilter):
        def __init__(self, app, widget):
            super().__init__()
            self.tap = widget.tap
            keyboard = Device(1, 6, 0x100, int(widget.winId()))
            if not c.windll.user32.RegisterRawInputDevices(
                    c.byref(keyboard), 1, c.sizeof(keyboard)):
                raise OSError("Raw input unavailable")
            app.installNativeEventFilter(self)

        def nativeEventFilter(self, kind, message):
            # WM_INPUT, including release events. Never request the input payload.
            if bytes(kind) == b"windows_generic_MSG":
                if w.MSG.from_address(int(message)).message == 0xff:
                    self.tap()
            return False, 0

elif sys.platform == "darwin":
    from PySide6.QtCore import QTimer

    class Keyboard(QTimer):
        def __init__(self, app, widget):
            super().__init__(widget)
            framework = c.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
            age = framework.CGEventSourceSecondsSinceLastEventType
            age.argtypes = [c.c_int, c.c_uint32]
            age.restype = c.c_double
            self.timeout.connect(lambda: widget.tap() if age(0, 10) < .08 else None)
            self.start(80)
elif sys.platform.startswith("linux"):
    from PySide6.QtCore import QTimer, QSocketNotifier

    class Mask(c.Structure):
        _fields_ = [("device", c.c_int), ("length", c.c_int), ("bits", c.c_void_p)]

    class Keyboard:
        def __init__(self, app, widget):
            self.widget = widget
            if app.platformName().startswith("wayland"):
                self.idle_monitor()
                return
            if app.platformName() != "xcb":
                raise OSError("No X11 display")
            x = self.x = c.CDLL("libX11.so.6")
            self.xi = c.CDLL("libXi.so.6")
            x.XOpenDisplay.restype = c.c_void_p
            display = self.display = c.c_void_p(x.XOpenDisplay(None))
            if not display:
                raise OSError("No display")
            app.aboutToQuit.connect(lambda: x.XCloseDisplay(display))
            major, minor = c.c_int(2), c.c_int(0)
            if self.xi.XIQueryVersion(display, c.byref(major), c.byref(minor)):
                raise OSError("XInput2 unavailable")
            x.XDefaultRootWindow.restype = c.c_ulong
            root = c.c_ulong(x.XDefaultRootWindow(display))
            bits = (c.c_ubyte * 2)(0, 1 << 5)  # XI_RawKeyPress only
            mask = Mask(1, 2, c.addressof(bits))
            if self.xi.XISelectEvents(display, root, c.byref(mask), 1):
                raise OSError("Cannot subscribe")
            x.XFlush(display)
            self.watcher = QSocketNotifier(x.XConnectionNumber(display), QSocketNotifier.Read)
            self.watcher.activated.connect(self.drain)

        def drain(self):
            event = (c.c_long * 24)()
            while self.x.XPending(self.display):
                self.x.XNextEvent(self.display, c.byref(event))
                if c.c_int.from_buffer(event).value == 35:
                    self.widget.tap()

        def idle_monitor(self):
            from PySide6.QtDBus import QDBusInterface, QDBusMessage
            monitor = self.monitor = QDBusInterface(
                "org.gnome.Mutter.IdleMonitor", "/org/gnome/Mutter/IdleMonitor/Core",
                "org.gnome.Mutter.IdleMonitor")
            if not monitor.isValid():
                raise OSError("Desktop idle monitor unavailable")
            monitor.setTimeout(80)

            def sample():
                reply = monitor.call("GetIdletime")
                if reply.type() == QDBusMessage.ReplyMessage and reply.arguments()[0] < 110:
                    self.widget.tap()

            self.poll = QTimer(self.widget)
            self.poll.timeout.connect(sample)
            self.poll.start(110)

else:
    Keyboard = None

