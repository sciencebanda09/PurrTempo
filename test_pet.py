import tempfile
import unittest
import sys
import socket
import select
import time
from switches import SWITCHES, synthesize
from pathlib import Path
from xml.etree import ElementTree as ET

from art import COATS, OUTFITS, portrait
from main import QApplication, Pet, QSettings, STYLE, Keyboard, look_towards
from timer import Timer


class ArtTests(unittest.TestCase):
    def test_artwork(self):
        self.assertEqual(len(COATS), 6)
        self.assertEqual(len(OUTFITS), 6)
        for coat in COATS:
            for outfit in OUTFITS:
                for mood in ({}, {"happy": True, "swing": 6},
                             {"rest": True, "swing": -6},
                             {"paw": 2, "blink": True},
                             {"angry": True, "swing": 4},
                             {"look_x": -4, "look_y": 2},
                             {"look_x": 4, "look_y": -3}):
                    svg = portrait(coat, outfit=outfit, **mood)
                    self.assertTrue(svg.startswith(b"<svg"))
                    ET.fromstring(svg)
        self.assertIn(b"#ff7999", portrait("Marmalade", happy=True))
        self.assertIn(b"#ff5d73", portrait("Marmalade", angry=True))
        self.assertNotEqual(portrait("Marmalade", look_x=-4), portrait("Marmalade", look_x=4))
        self.assertEqual(look_towards(0, 0), (0, 0))
        self.assertLess(look_towards(-200, 0)[0], 0)
        self.assertGreater(look_towards(200, 0)[0], 0)
        self.assertLess(look_towards(0, -200)[1], 0)
        self.assertGreater(look_towards(0, 200)[1], 0)


class TimerTests(unittest.TestCase):
    def test_switches(self):
        for name in SWITCHES:
            samples = synthesize(name, 1)
            self.assertGreater(max(samples), 1000)
            self.assertEqual(samples, synthesize(name, 1))

    def test_pause_and_completion(self):
        now = 0
        t = Timer(1, 2, lambda: now)
        t.toggle()
        now = 5.5
        t.toggle()
        now = 100
        self.assertEqual(t.seconds(), 55)
        t.toggle()
        now = 154.4
        self.assertFalse(t.tick())
        now = 155
        self.assertTrue(t.tick())
        self.assertFalse(t.tick())
        self.assertEqual(t.seconds(), 120)
        self.assertFalse(t.running)
        t.toggle()
        now += 120
        self.assertTrue(t.tick())
        self.assertEqual(t.phase, 0)


class PetTests(unittest.TestCase):
    def test_widget(self):
        app = QApplication.instance() or QApplication([])
        app.setStyleSheet(STYLE)
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "settings.ini")
            pet = Pet(QSettings(path, QSettings.IniFormat))
            pet.show()
            app.processEvents()
            pet.configure()
            app.processEvents()
            pet.dialog.close()
            app.processEvents()
            self.assertTrue(pet.isVisible())
            self.assertFalse(app.quitOnLastWindowClosed())
            if sys.platform == "win32":
                import ctypes
                from ctypes import wintypes
                k = Keyboard(app, pet)
                msg = wintypes.MSG()
                msg.message = 0xff
                k.nativeEventFilter(b"windows_generic_MSG", ctypes.addressof(msg))
                self.assertEqual(pet.paw, 1)
                app.removeNativeEventFilter(k)
            elif Keyboard:
                k = Keyboard(app, pet)
                app.processEvents()
            pet.block.setChecked(True)
            self.assertTrue(pet.guard.isListening())

            def signal(path="/focus"):
                with socket.create_connection(("127.0.0.1", 47321), timeout=2) as client:
                    client.sendall(f"GET {path} HTTP/1.1\r\nHost: localhost\r\n\r\n".encode())
                    deadline = time.monotonic() + 5
                    while time.monotonic() < deadline:
                        app.processEvents()
                        if select.select([client], [], [], .01)[0]:
                            return client.makefile("rb").read().split(b"\r\n\r\n")[1]
                    self.fail("No response from the local guard")

            self.assertEqual(signal(), b"false")
            self.assertEqual(signal("/blocked"), b"false")
            self.assertFalse(pet.angry)
            pet.start.click()
            self.assertEqual(signal(), b"true")
            self.assertEqual(signal("/blocked"), b"true")
            self.assertTrue(pet.angry)
            self.assertGreater(pet.angry_until - time.monotonic(), 2.5)
            pet.block.setChecked(False)
            self.assertTrue(pet.timer.running)
            pet.timer.deadline = 0
            pet.tray.hide()
            pet.refresh()
            self.assertEqual(pet.timer.phase, 1)
            self.assertTrue(pet.outfit.model().item(1).isEnabled())
            pet.outfit.setCurrentIndex(1)
            self.assertEqual(pet.s.value("sessions", type=int), 1)
            pet.skip()
            pet.duration(0, 120)
            self.assertEqual(pet.digits.text(), "120:00")
            pet.coat.setCurrentIndex(2)
            for name in ("First", "Second & third"):
                pet.entry.setText(name)
                pet.add()
            pet.items.setCurrentRow(1)
            pet.promote()
            self.assertEqual(pet.note.toolTip(), "Second & third")
            pet.done()
            pet.s.sync()
            pet.hide()
            restored = Pet(QSettings(path, QSettings.IniFormat))
            self.assertEqual(restored.tasks, ["First"])
            self.assertEqual(restored.coat.currentIndex(), 2)
            self.assertEqual(restored.outfit.currentData(), "Bow tie")
            self.assertEqual(restored.timer.minutes[0], 120)
            restored.tray.hide()
