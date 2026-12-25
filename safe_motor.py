import socket
import time
import threading
from motor_protocol import make_packet

class SafeMotor:
    def __init__(self):
        self.socket = socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM
        )
        self.socket.settimeout(0.05)

        self.car = ("172.16.11.1", 23458)
        self.lock = threading.Lock()
        self.packet = make_packet(0, 0)
        self.last_frame = 0
        self.deadline = 0
        self.used = False
        self.running = True

        self.worker = threading.Thread(target=self.loop)
        self.worker.start()

    def arm(self):
        with self.lock:
            if not self.used:
                self.deadline = time.monotonic() + 60
                self.used = True

    def update(self, wheel, speed, stamp):
        with self.lock:
            wheel = max(-20, min(20, wheel))
            speed = max(0, min(max(40, 70 - 3 * abs(wheel)), speed))

            self.packet = make_packet(wheel, speed)
            self.last_frame = stamp

            if speed == 0:
                if self.deadline > 0:
                    print("STOP: NO VALID LANE OR FRAME", flush=True)
                self.deadline = 0

    def loop(self):
        stop = make_packet(0, 0)

        try:
            while self.running:
                with self.lock:
                    now = time.monotonic()

                    if (now < self.deadline and
                        now - self.last_frame < 0.2):
                        packet = self.packet
                    else:
                        if self.deadline > 0:
                            if now >= self.deadline:
                                print("STOP: TIME LIMIT", flush=True)
                            else:
                                print("STOP: FRAME TIMEOUT", flush=True)
                        self.deadline = 0
                        packet = stop

                self.socket.sendto(packet, self.car)
                time.sleep(0.05)

        except OSError as e:
            print("CONNECTION LOST:", e)

        finally:
            for i in range(20):
                try:
                    self.socket.sendto(stop, self.car)
                except OSError:
                    pass
                time.sleep(0.05)

            self.socket.close()

    def close(self):
        self.running = False
        self.worker.join()
