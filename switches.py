"""Short, original switch sounds. No samples or audio input needed."""
from array import array
from math import exp, sin, tau
from random import Random

RATE = 44100
SWITCHES = {"Thock": (390, 1250), "Click": (970, 3800), "Cream": (260, 860)}


def synthesize(name, side):
    low, high = SWITCHES[name]
    rng = Random(side)
    result = array("h")
    for i in range(int(RATE * .075)):
        t = i / RATE * (1 + side * .018)
        value = 0
        for onset, gain in ((0, .55), (.009, 1), (.044, .32)):
            x = t - onset
            if x >= 0:
                value += gain * (sin(tau * low * x) * exp(-132*x)
                                 + sin(tau * high * x) * exp(-370*x)
                                 + rng.uniform(-1, 1) * exp(-570*x))
        result.append(int(8000 * value))
    return result


class Switches:
    def __init__(self):
        self.device = None
        self.cache = {}
        self.pending = None

    def stream(self):
        frames = yield b""
        data = array("h")
        while True:
            if self.pending is not None:
                data, self.pending = self.pending, None
            chunk, data = data[:frames], data[frames:]
            chunk.extend(array("h", [0]) * (frames - len(chunk)))
            frames = yield chunk

    def play(self, name, side, volume):
        if name == "Silent" or not volume:
            self.close()
            return
        if not self.device:
            import miniaudio
            output = miniaudio.PlaybackDevice(nchannels=1, sample_rate=RATE,
                                               buffersize_msec=25)
            stream = self.stream()
            next(stream)
            output.start(stream)
            self.device = output
        key = name, side, volume
        if key not in self.cache:
            self.cache[key] = array("h", (int(x * volume / 100)
                                           for x in synthesize(name, side)))
        self.pending = self.cache[key]

    def close(self):
        if self.device:
            self.device.close()
            self.device = None
        self.pending = None
