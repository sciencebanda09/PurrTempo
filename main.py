import sys
import time
import math
from datetime import date

from PySide6.QtCore import Qt, QTimer, QSettings, QRectF
from PySide6.QtGui import QPainter, QColor, QIcon, QPixmap, QCursor
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QApplication, QWidget, QDialog, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QLineEdit, QListWidget, QSpinBox, QComboBox, QCheckBox, QMenu, QSystemTrayIcon, QTabWidget,
)
from activity import Keyboard
from art import COATS, OUTFITS, portrait
from switches import Switches, SWITCHES
from guard import Guard
from timer import Timer

STYLE = """
QDialog, QMenu {background:#292437; color:white}
QWidget {color:#fff8ed; font: 14px "Segoe UI"}
QPushButton, QLineEdit, QSpinBox, QComboBox, QListWidget, QAbstractItemView {
    background:#413951; border:0; border-radius:9px; padding:8px;
    selection-background-color:#766592}
QPushButton:hover, QMenu::item:selected {background:#66597e}
QPushButton#start {background:#a1efcf; color:#282137; font:bold 18px "Segoe UI Symbol"; border-radius:18px; padding:0}
QPushButton#start:hover {background:#d1ffeb}
QPushButton#options {font:bold 17px "Segoe UI";padding:0;border-radius:15px}
QLabel#digits {font:bold 24px "Consolas"}
QLabel#phase {font:bold 10px "Segoe UI";color:#bcb1d6;letter-spacing:1px}
QMenu::item {padding:7px 18px}
QTabWidget::pane {border:0}
QTabBar::tab {padding:9px 16px; background:#413951}
QTabBar::tab:selected {color:#292437;background:#a1efcf}
QDialog QWidget {font-family: sans-serif}
"""


def look_towards(dx, dy):
    dist = math.hypot(dx, dy)
    if dist < 24:
        return (0, 0)
    reach = min(1.0, dist / 140)
    return (round(4 * dx / dist * reach), round(3 * dy / dist * reach))


class Pet(QWidget):
    def __init__(self, settings):
        super().__init__(None, Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        app = QApplication.instance()
        if app:
            app.setQuitOnLastWindowClosed(False)
        self.setAttribute(Qt.WA_TranslucentBackground)
        if sys.platform == "darwin":
            self.setAttribute(Qt.WA_MacAlwaysShowToolWindow)
        self.setFixedSize(260, 252)
        self.s = settings
        self.timer = Timer(*(settings.value(k, n, type=int) for k, n in
                             (("Focus", 25), ("Break", 5))))
        self.tasks = settings.value("tasks", [], type=list)
        self.drag = None
        self.paw = 0
        self.last = -1
        self.blink = False
        self.keyboard = None
        self.frames = {}
        self.sound = Switches()
        self.guard = Guard(self)
        self.total = settings.value("total", settings.value("sessions", 0, type=int), type=int)
        self.swing = 0
        self.happy_until = 0
        self.happy = False
        self.angry_until = 0
        self.angry = False
        self.look = (0, 0)
        self.start = QPushButton(self, objectName="start")
        self.start.setGeometry(48, 165, 36, 36)
        self.start.clicked.connect(self.toggle)
        self.phase = QLabel(self, objectName="phase")
        self.phase.setGeometry(99, 159, 84, 17)
        self.digits = QLabel(self, objectName="digits")
        self.digits.setGeometry(98, 173, 85, 31)
        options = QPushButton("···", self, objectName="options")
        options.setGeometry(182, 168, 30, 30)
        options.setToolTip("Tasks and settings")
        options.clicked.connect(self.configure)
        for child in (self.phase, self.digits):
            child.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.note = QPushButton(self)
        self.note.setGeometry(28, 217, 204, 32)
        self.note.clicked.connect(self.configure)
        self.setToolTip("Drag to move  •  Click to pet  •  Right-click for menu")
        self.make_dialog()
        self.menu = QMenu(self)
        self.menu.addAction("Tasks and settings", self.configure)
        self.menu.addAction("Reset timer", self.reset)
        self.menu.addAction("Skip phase", self.skip)
        self.visibility = self.menu.addAction("Hide cat", self.show_hide)
        self.menu.addAction("Quit PurrTempo", QApplication.quit)
        self.tray = QSystemTrayIcon(self)
        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.tray_click)
        self.visibility.setVisible(QSystemTrayIcon.isSystemTrayAvailable())
        self.appearance()
        if self.visibility.isVisible():
            self.tray.show()
        screen = QApplication.primaryScreen().availableGeometry()
        pos = settings.value("position", screen.bottomRight() - self.rect().bottomRight())
        if not any(s.availableGeometry().contains(self.rect().translated(pos).center())
                   for s in QApplication.screens()):
            pos = screen.center() - self.rect().center()
        self.move(pos)
        self.release = QTimer(self, singleShot=True, interval=135)
        self.release.timeout.connect(self.lift)
        self.clock = QTimer(self, interval=125)
        self.clock.timeout.connect(self.refresh)
        self.clock.start()
        self.eye_clock = QTimer(self, interval=50)
        self.eye_clock.timeout.connect(self.track_cursor)
        self.eye_clock.start()
        self.refresh()

    def make_dialog(self):
        self.dialog = QDialog(self)
        self.dialog.setAttribute(Qt.WA_QuitOnClose, False)
        self.dialog.setWindowTitle("PurrTempo")
        self.dialog.setMinimumWidth(355)
        outer = QVBoxLayout(self.dialog)
        tabs = QTabWidget()
        outer.addWidget(tabs)

        def tab(name):
            page = QWidget()
            tabs.addTab(page, name)
            column = QVBoxLayout(page)
            column.setSpacing(12)
            column.setAlignment(Qt.AlignTop)
            return column

        layout = tab("Focus")

        def row(*widgets):
            group = QHBoxLayout()
            for widget in widgets:
                group.addWidget(widget)
            layout.addLayout(group)

        self.stats = QLabel()
        layout.addWidget(self.stats)
        self.entry = QLineEdit(placeholderText="What are you working on?")
        self.entry.setMaxLength(180)
        self.entry.returnPressed.connect(self.add)
        row(self.entry, QPushButton("Add", clicked=self.add))
        self.items = QListWidget()
        self.items.addItems(self.tasks)
        self.items.setMaximumHeight(125)
        self.items.setCurrentRow(0)
        layout.addWidget(self.items)
        row(QPushButton("Done", clicked=self.done),
            QPushButton("Move to top", clicked=self.promote))
        for i, name in enumerate(("Focus", "Break")):
            spin = QSpinBox(minimum=1, maximum=180, suffix=" min")
            spin.setValue(self.timer.minutes[i])
            spin.valueChanged.connect(lambda n, phase=i: self.duration(phase, n))
            row(QLabel(name), spin)
        row(QPushButton("Reset timer", clicked=self.reset),
            QPushButton("Skip phase", clicked=self.skip))
        layout = tab("Cat")
        self.coat = QComboBox()
        self.coat.addItems(COATS)
        self.coat.setCurrentText(self.s.value("coat", "Marmalade"))
        self.coat.currentTextChanged.connect(self.appearance)
        row(QLabel("Coat"), self.coat)
        self.outfit = QComboBox()
        self.unlock()
        self.outfit.currentIndexChanged.connect(self.wear)
        row(QLabel("Outfit"), self.outfit)
        self.progress = QLabel()
        layout.addWidget(self.progress)
        self.react = QCheckBox("Tap along with keyboard activity")
        self.react.setChecked(self.s.value("react", True, type=bool))
        self.react.toggled.connect(lambda v: self.s.setValue("react", v))
        layout.addWidget(self.react)
        self.switch = QComboBox()
        self.switch.addItems(["Silent", *SWITCHES])
        self.switch.setCurrentText(self.s.value("switch", "Silent"))
        self.volume = QSpinBox(maximum=100, suffix=" %")
        self.volume.setValue(self.s.value("volume", 45, type=int))
        self.switch.currentTextChanged.connect(self.preview)
        self.volume.valueChanged.connect(self.preview)
        row(QLabel("Switch"), self.switch, self.volume)
        self.audio_status = QLabel()
        layout.addWidget(self.audio_status)
        layout = tab("Sites")
        self.block = QCheckBox("Enable focus guard")
        self.block.toggled.connect(self.enable_guard)
        layout.addWidget(self.block)
        self.guard_status = QLabel()
        layout.addWidget(self.guard_status)
        self.block.setChecked(self.s.value("guard", False, type=bool))
        help_text = QLabel(
            'Install the <a style="color:#a1efcf" href="https://github.com/sciencebanda09/PurrTempo#focus-guard">browser extension</a> '
            'and choose sites in its popup. During focus, those pages are covered until you pause or take a break. '
            'The extension checks the timer on this computer. No URLs are sent to the cat.')
        help_text.setOpenExternalLinks(True)
        help_text.setWordWrap(True)
        layout.addWidget(help_text)
        layout = outer
        row(QPushButton("Quit", clicked=QApplication.quit), QPushButton("Close", clicked=self.dialog.close))
        self.tabs = tabs
        for button in self.dialog.findChildren(QPushButton):
            button.setAutoDefault(False)
        self.save_tasks()

    def enable_guard(self, enabled):
        ok = self.guard.enable(enabled)
        if not ok:
            self.block.setChecked(False)
        self.guard_status.setText("Local signal on" if ok and enabled else
                                  "Off" if ok else "Port 47321 unavailable")
        self.s.setValue("guard", enabled and ok)

    def unlock(self):
        self.outfit.blockSignals(True)
        self.outfit.clear()
        for name, (goal, _) in OUTFITS.items():
            available = self.total >= goal
            self.outfit.addItem(name if available else f"{name} · {goal} sessions", name)
            self.outfit.model().item(self.outfit.count()-1).setEnabled(available)
            if available and name == self.s.value("outfit", "Plain"):
                self.outfit.setCurrentIndex(self.outfit.count()-1)
        self.outfit.blockSignals(False)

    def wear(self):
        self.s.setValue("outfit", self.outfit.currentData())
        self.appearance()

    def preview(self):
        self.s.setValue("switch", self.switch.currentText())
        self.s.setValue("volume", self.volume.value())
        self.play(1)

    def play(self, side):
        try:
            self.sound.play(self.switch.currentText(), side, self.volume.value())
            self.audio_status.clear()
        except Exception as exc:
            self.switch.setCurrentText("Silent")
            self.audio_status.setText("Audio unavailable")
            self.audio_status.setToolTip(str(exc))

    def configure(self):
        self.tabs.setCurrentIndex(0)
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
        self.entry.setFocus()

    def add(self):
        task = self.entry.text().strip()
        if task:
            self.items.addItem(task)
            self.entry.clear()
            self.items.setCurrentRow(0)
            self.save_tasks()

    def done(self):
        if self.items.currentRow() >= 0:
            self.happy_until = time.monotonic() + 2
            self.items.takeItem(self.items.currentRow())
            self.save_tasks()

    def scold(self, seconds=3.0):
        self.angry_until = max(self.angry_until, time.monotonic() + seconds)
        self.happy_until = 0
        self.refresh()
        self.update()

    def promote(self):
        if self.items.currentRow() > 0:
            self.items.insertItem(0, self.items.takeItem(self.items.currentRow()))
            self.items.setCurrentRow(0)
            self.save_tasks()

    def save_tasks(self):
        tasks = [self.items.item(i).text() for i in range(self.items.count())]
        self.s.setValue("tasks", tasks)
        task = tasks[0] if tasks else ""
        self.note.setVisible(bool(task))
        self.note.setToolTip(task)
        self.note.setText(self.note.fontMetrics().elidedText(task, Qt.ElideRight, 180).replace("&", "&&"))

    def appearance(self):
        coat = self.coat.currentText()
        self.s.setValue("coat", coat)
        self.frames.clear()
        icon = QPixmap(128, 128)
        icon.fill(Qt.transparent)
        painter = QPainter(icon)
        QSvgRenderer(portrait(coat, outfit=self.outfit.currentData())).render(painter, QRectF(-25, 10, 178, 106))
        painter.end()
        self.tray.setIcon(QIcon(icon))
        self.setWindowIcon(QIcon(icon))
        self.update()

    def duration(self, phase, minutes):
        self.timer.minutes[phase] = minutes
        self.s.setValue(("Focus", "Break")[phase], minutes)
        if phase == self.timer.phase and not self.timer.running:
            self.reset()

    def toggle(self):
        self.refresh()
        self.timer.toggle()
        self.refresh()

    def reset(self):
        self.timer.reset()
        self.refresh()

    def skip(self):
        self.timer.advance()
        self.refresh()
        self.update()

    def refresh(self):
        today = date.today().isoformat()
        count = self.s.value("sessions", 0, type=int) if self.s.value("day") == today else 0
        if self.timer.tick():
            if self.timer.phase:
                count += 1
                self.total += 1
                self.s.setValue("total", self.total)
                self.unlock()
                self.happy_until = time.monotonic() + 3
                self.s.setValue("day", today)
                self.s.setValue("sessions", count)
            message = "Time for a break" if self.timer.phase else "Ready to focus?"
            if self.tray.isVisible():
                self.tray.showMessage("PurrTempo", message)
            QApplication.beep()
            self.update()
        self.stats.setText(f"Today   •   {count} focus sessions completed")
        self.progress.setText(f"{self.total} sessions completed overall")
        mins, secs = divmod(self.timer.seconds(), 60)
        digits = f"{mins:02}:{secs:02}"
        phase = "BREAK" if self.timer.phase else "FOCUS"
        self.phase.setText(phase)
        self.digits.setText(digits)
        self.start.setText("Ⅱ" if self.timer.running else "▶")
        self.start.setToolTip("Pause" if self.timer.running else "Start")
        self.tray.setToolTip(f"PurrTempo   {phase}   {digits}")
        now = time.monotonic()
        cycle = now % 5
        blink = cycle < .14 or .3 <= cycle < .44
        state = (blink, round(6*math.sin(now*2.5)), now < self.happy_until, now < self.angry_until)
        if state != (self.blink, self.swing, self.happy, self.angry):
            self.blink, self.swing, self.happy, self.angry = state
            self.update()

    def track_cursor(self):
        if not self.isVisible():
            return
        local = self.mapFromGlobal(QCursor.pos())
        look = look_towards(local.x() - 130, local.y() - 74)
        if look != self.look:
            self.look = look
            self.update()

    def tap(self):
        now = time.monotonic()
        if self.react.isChecked() and now - self.last > .075:
            self.last = now
            self.side = 3 - getattr(self, "side", 2)
            self.paw = self.side
            self.play(self.side)
            self.release.start()
            self.update()

    def lift(self):
        self.paw = 0
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#292437"))
        painter.drawRoundedRect(34, 139, 192, 73, 24, 24)
        key = (self.paw, self.blink, self.timer.phase, self.outfit.currentData(), self.swing,
               self.happy, self.angry, *self.look)
        if key not in self.frames:
            if len(self.frames) >= 480:
                self.frames.pop(next(iter(self.frames)))
            self.frames[key] = QSvgRenderer(portrait(self.coat.currentText(), *key))
        self.frames[key].render(painter, QRectF(0, 0, 260, 154))

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag = event.globalPosition().toPoint() - self.pos()
            self.happy_until = max(self.happy_until, time.monotonic() + 1.4)
            self.tap()
            if sys.platform.startswith("linux") and self.windowHandle().startSystemMove():
                self.drag = None

    def mouseMoveEvent(self, event):
        if self.drag is not None:
            self.move(event.globalPosition().toPoint() - self.drag)

    def mouseReleaseEvent(self, event):
        self.drag = None
        self.s.setValue("position", self.pos())

    def contextMenuEvent(self, event):
        self.menu.popup(event.globalPos())

    def closeEvent(self, event):
        QApplication.quit()

    def tray_click(self, reason):
        if reason == QSystemTrayIcon.Trigger:
            self.show_hide()

    def show_hide(self):
        self.setVisible(not self.isVisible())
        self.visibility.setText("Hide cat" if self.isVisible() else "Show cat")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setStyleSheet(STYLE)
    widget = Pet(QSettings("PurrTempo", "PurrTempo"))
    app.aboutToQuit.connect(widget.sound.close)
    widget.show()
    if Keyboard:
        try:
            widget.keyboard = Keyboard(app, widget)
        except OSError:
            pass
    if sys.platform.startswith("linux") and widget.keyboard:
        widget.react.setText("Tap with desktop activity")
    elif not widget.keyboard:
        widget.react.setText("Tap when clicking the cat")
    sys.exit(app.exec())

