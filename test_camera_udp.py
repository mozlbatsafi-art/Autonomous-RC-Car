import socket
import struct
import threading
import time
import camera_udp

camera_udp.CAR_IP = "127.0.0.1"

def replay():
    time.sleep(0.5)

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
        with open("car_capture2.pcap", "rb") as file:
            file.read(24)

            while True:
                header = file.read(16)

                if len(header) < 16:
                    break

                _, _, length, _ = struct.unpack("<IIII", header)
                packet = file.read(length)

                if len(packet) < 42:
                    continue

                if packet[12:14] != b"\x08\x00":
                    continue

                ip = packet[14:]

                if ip[9] != 17:
                    continue

                ihl = (ip[0] & 15) * 4
                port = struct.unpack_from("!H", ip, ihl)[0]
                data = ip[ihl + 8:]

                if port == 47049:
                    sender.sendto(data, ("127.0.0.1", 52528))
                    time.sleep(0.001)

if __name__ == "__main__":
    threading.Thread(target=replay, daemon=True).start()
    camera_udp.capture_video()
