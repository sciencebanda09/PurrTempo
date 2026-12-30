"""Read-only loopback signal for the optional browser companion."""
from PySide6.QtNetwork import QTcpServer, QHostAddress
from PySide6.QtCore import QTimer


class Guard(QTcpServer):
    def __init__(self, pet):
        super().__init__(pet)
        self.pet = pet
        self.timer = pet.timer
        self.newConnection.connect(self.accept_clients)

    def enable(self, enabled):
        if not enabled:
            self.close()
            return True
        return self.isListening() or self.listen(QHostAddress.SpecialAddress.LocalHost, 47321)

    def accept_clients(self):
        while self.hasPendingConnections():
            sock = self.nextPendingConnection()
            sock.setReadBufferSize(4096)
            sock.disconnected.connect(sock.deleteLater)
            QTimer.singleShot(2000, sock, sock.abort)
            sock.readyRead.connect(lambda s=sock: self.respond(s))
            self.respond(sock)

    def active(self):
        t = self.timer
        return self.isListening() and t.running and not t.phase and t.seconds() > 0

    def respond(self, sock):
        if not sock.canReadLine():
            return
        line = bytes(sock.readLine())
        focus = line.startswith(b"GET /focus HTTP/")
        blocked = line.startswith(b"GET /blocked HTTP/")
        if not (focus or blocked):
            sock.abort()
            return
        active = self.active()
        if blocked and active:
            self.pet.scold()
        sock.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
                   b"Cache-Control: no-store\r\nConnection: close\r\n\r\n"
                   + (b"true" if active else b"false"))
        sock.disconnectFromHost()
