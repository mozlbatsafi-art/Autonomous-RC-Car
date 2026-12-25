import socket
import struct
import time

CAR_IP = "172.16.11.1"
CONTROL_PORT = 23459
VIDEO_PORT = 52528

def capture_video(on_frame=None):
    frames = {}
    saved = 0

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as video, \
         socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as control:

        video.bind(("", VIDEO_PORT))
        video.settimeout(0.5)
        control.bind(("", CONTROL_PORT))

        command = bytes.fromhex(
            "a88a200008000000010002000000"
        ) + struct.pack("<H", VIDEO_PORT)

        control.sendto(command, (CAR_IP, CONTROL_PORT))

        print("Waiting for camera...")
        end = time.monotonic() + 80

        with open("live_capture.h264", "wb") as output:
            while time.monotonic() < end:
                try:
                    data, address = video.recvfrom(65535)
                except socket.timeout:
                    continue

                if address[0] != CAR_IP:
                    continue

                if len(data) < 32:
                    continue

                if data[:4] != bytes.fromhex("c66ca55a"):
                    continue

                size, number, timestamp, _, count, index, offset, length = \
                    struct.unpack_from("<IIIIHHII", data, 4)

                key = (number, timestamp)
                frame = frames.setdefault(key, {})
                frame[offset] = data[32:32 + length]

                if len(frame) == count:
                    raw = b"".join(frame[k] for k in sorted(frame))
                    del frames[key]

                    if len(raw) != size:
                        continue

                    if saved == 0 and not raw.startswith(
                        bytes.fromhex("0000000167")
                    ):
                        continue

                    output.write(raw)
                    if on_frame is not None:
                        on_frame(raw)
                    saved += 1

        print("Video units saved:", saved)


if __name__ == "__main__":
    capture_video()
