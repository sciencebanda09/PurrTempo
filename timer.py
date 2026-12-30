"""Countdown transitions, independent of the UI."""
from math import ceil
from time import monotonic


class Timer:
    def __init__(self, focus=25, rest=5, clock=monotonic):
        self.minutes = [focus, rest]
        self.clock = clock
        self.phase = 0
        self.reset()

    def reset(self):
        self.deadline = None
        self.left = self.minutes[self.phase] * 60

    @property
    def running(self):
        return self.deadline is not None

    def toggle(self):
        if self.running:
            self.left = max(0, self.deadline - self.clock())
            self.deadline = None
        else:
            self.deadline = self.clock() + self.left

    def seconds(self):
        return max(0, ceil(self.deadline - self.clock() if self.running else self.left))

    def advance(self):
        self.phase = 1 - self.phase
        self.reset()

    def tick(self):
        if self.running and self.seconds() == 0:
            self.advance()
            return True
        return False
